import json
import os
from kivy.uix.screenmanager import Screen
from kivymd.uix.datatables import MDDataTable
from kivy.metrics import dp
from kivymd.uix.menu import MDDropdownMenu
from kivymd.uix.dialog import MDDialog
from kivymd.uix.button import MDRaisedButton
from kivymd.uix.snackbar import Snackbar

class DaftarAntreanScreen(Screen):
    def __init__(self, **kwargs):
        super(DaftarAntreanScreen, self).__init__(**kwargs)
        self.poli_menu = None
        self.status_menu = None
        self.current_selected_row = None
        self.dialog = None

    def on_enter(self, *args):
        self.load_antrean_table()
        self.setup_poli_filter()

    def load_antrean_data(self):
        try:
            if not os.path.exists('antrean.json') or os.path.getsize('antrean.json') == 0:
                return []  # File tidak ada atau kosong → kembalikan list kosong

            with open('antrean.json', 'r') as f:
                data = json.load(f)
                if not isinstance(data, list):
                    raise ValueError("Data antrean harus berupa list")
                for item in data:
                    if not all(key in item for key in ["nomor", "pasien", "poli", "tanggal", "status"]):
                        raise ValueError("Format data antrean tidak valid")
                return data
        except Exception as e:
            print(f"Error loading antrean data: {e}")
            return []  # Kalau error → anggap tidak ada data

    def load_antrean_table(self, poli_filter="Semua Poli"):
        self.ids.table_container.clear_widgets()
        antrean_data = self.load_antrean_data()

        if poli_filter != "Semua Poli":
            antrean_data = [item for item in antrean_data if item["poli"] == poli_filter]

        if not antrean_data:
            # Tampilkan pesan jika kosong
            from kivy.uix.label import Label
            self.ids.table_container.add_widget(Label(text="Belum ada antrean."))
            return

        table = MDDataTable(
            size_hint=(1, 1),
            check=False,
            column_data=[
                ("No. Antrean", dp(25)),
                ("Nama Pasien", dp(40)),
                ("Poli", dp(30)),
                ("Tanggal", dp(30)),
                ("Status", dp(30)),
            ],
            row_data=[
                (item["nomor"], item["pasien"], item["poli"], item["tanggal"], item["status"])
                for item in antrean_data
            ]
        )
        table.bind(on_row_press=self.on_row_press)
        self.ids.table_container.add_widget(table)

    def setup_poli_filter(self):
        poli_options = [
            {"text": "Semua Poli", "on_release": lambda x="Semua Poli": self.filter_by_poli(x)},
            {"text": "Umum", "on_release": lambda x="Umum": self.filter_by_poli(x)},
            {"text": "Gigi", "on_release": lambda x="Gigi": self.filter_by_poli(x)},
            {"text": "Anak", "on_release": lambda x="Anak": self.filter_by_poli(x)},
        ]

        self.poli_menu = MDDropdownMenu(
            caller=self.ids.poli_filter_btn,
            items=poli_options,
            width_mult=4,
        )

    def filter_by_poli(self, poli_name):
        self.ids.poli_filter_btn.text = poli_name
        self.load_antrean_table(poli_name)
        if self.poli_menu:
            self.poli_menu.dismiss()

    def search_antrean(self, query):
        query = query.lower().strip()
        antrean_data = self.load_antrean_data()

        if not query:
            self.load_antrean_table(self.ids.poli_filter_btn.text)
            return

        filtered_data = [
            item for item in antrean_data 
            if query in item["nomor"].lower() or query in item["pasien"].lower()
        ]

        self.ids.table_container.clear_widgets()
        if not filtered_data:
            from kivy.uix.label import Label
            self.ids.table_container.add_widget(Label(text="Hasil pencarian tidak ditemukan."))
            return

        table = MDDataTable(
            size_hint=(1, 1),
            column_data=[
                ("No. Antrean", dp(25)),
                ("Nama Pasien", dp(40)),
                ("Poli", dp(30)),
                ("Tanggal", dp(30)),
                ("Status", dp(30)),
            ],
            row_data=[
                (item["nomor"], item["pasien"], item["poli"], item["tanggal"], item["status"])
                for item in filtered_data
            ]
        )
        table.bind(on_row_press=self.on_row_press)
        self.ids.table_container.add_widget(table)

    def on_row_press(self, instance_table, instance_row):
        try:
            nomor_antrean = instance_row.text
            print(f"Nomor antrean terpilih: {nomor_antrean}")

            self.current_selected_row = nomor_antrean

            status_options = [
                {"text": "Menunggu", "on_release": lambda x="Menunggu": self.update_status(nomor_antrean, x)},
                {"text": "Dipanggil", "on_release": lambda x="Dipanggil": self.update_status(nomor_antrean, x)},
                {"text": "Selesai", "on_release": lambda x="Selesai": self.update_status(nomor_antrean, x)},
            ]

            if self.status_menu:
                self.status_menu.dismiss()

            self.status_menu = MDDropdownMenu(
                caller=instance_row,
                items=status_options,
                width_mult=4,
                position="bottom",
            )
            self.status_menu.open()
        except Exception as e:
            print(f"Error in on_row_press: {e}")

    def update_status(self, nomor_antrean, new_status):
        try:
            antrean_data = self.load_antrean_data()
            updated = False

            for item in antrean_data:
                print(f"Check: {item['nomor']} vs {nomor_antrean}")
                if item["nomor"] == nomor_antrean:
                    item["status"] = new_status
                    updated = True

                    if new_status == "Dipanggil":
                        self.open_rekam_medis_form(item)
                    elif new_status == "Selesai":
                        self.add_to_riwayat_konsultasi(item)
                    break

            if updated:
                with open('antrean.json', 'w') as f:
                    json.dump(antrean_data, f, indent=2)

                self.load_antrean_table(self.ids.poli_filter_btn.text)
                Snackbar(text=f"Status antrean {nomor_antrean} diubah menjadi {new_status}").open()
            else:
                print(f"Antrean dengan nomor {nomor_antrean} tidak ditemukan")

            if self.status_menu:
                self.status_menu.dismiss()
        except Exception as e:
            print(f"Error in update_status: {e}")

    def open_rekam_medis_form(self, antrean_data):
        rekam_medis_data = {
            "nomor_antrean": antrean_data["nomor"],
            "nama_pasien": antrean_data["pasien"],
            "poli": antrean_data["poli"],
            "dokter": antrean_data.get("dokter", ""),
            "tanggal": antrean_data["tanggal"]
        }

        rekam_medis_screen = self.manager.get_screen('rekam_medis')
        rekam_medis_screen.pasien_data = rekam_medis_data
        self.manager.current = 'rekam_medis'

    def add_to_riwayat_konsultasi(self, antrean_data):
        riwayat_file = 'riwayat_konsultasi.json'
        riwayat_data = []

        if os.path.exists(riwayat_file):
            with open(riwayat_file, 'r') as f:
                try:
                    riwayat_data = json.load(f)
                except json.JSONDecodeError:
                    riwayat_data = []

        new_riwayat = {
            "nomor_antrean": antrean_data["nomor"],
            "nama_pasien": antrean_data["pasien"],
            "poli": antrean_data["poli"],
            "dokter": antrean_data.get("dokter", ""),
            "tanggal": antrean_data["tanggal"],
            "status_pembayaran": "Lunas",
            "resep_obat": "Belum diisi"
        }

        riwayat_data.append(new_riwayat)

        with open(riwayat_file, 'w') as f:
            json.dump(riwayat_data, f, indent=2)

    def refresh_table(self):
        antrean_file = 'antrean.json'
        if os.path.exists(antrean_file):
            with open(antrean_file, 'r') as f:
                try:
                    antrean_data = json.load(f)
                except:
                    antrean_data = []
        else:
            antrean_data = []

        antrean_data = [item for item in antrean_data if item["status"] != "Selesai"]

        with open(antrean_file, 'w') as f:
            json.dump(antrean_data, f, indent=2)
            
        self.load_antrean_table(self.ids.poli_filter_btn.text)
