from kivy.metrics import dp
from kivy.uix.screenmanager import Screen, ScreenManager
from kivy.uix.popup import Popup
from kivy.uix.label import Label
from kivymd.app import MDApp
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.button import MDRaisedButton
from kivymd.uix.datatables import MDDataTable
from kivymd.uix.dialog import MDDialog
from kivymd.uix.textfield import MDTextField
from kivy.uix.scrollview import ScrollView
import json
import os

class RekamMedisScreen(Screen):
    def on_enter(self):
        self.dialog = None
        self.load_table_data()

    def load_table_data(self):
        self.ids.table_area.clear_widgets()

        data = []
        if os.path.exists("rekam_medis_export.json"):
            try:
                with open("rekam_medis_export.json", "r") as f:
                    data = json.load(f)
                    if not isinstance(data, list):
                        data = []
            except:
                data = []

        row_data = [
            (
                d.get("nama_pasien", "N/A"),
                d.get("keluhan", "N/A"),
                d.get("diagnosa", "N/A"),
                d.get("obat", "N/A"),
                d.get("tindakan", "N/A"),
                d.get("tanggal", "N/A")
            ) for d in data
        ]

        table = MDDataTable(
            size_hint=(1, 1),
            column_data=[
                ("Nama Pasien", dp(25)),
                ("Keluhan", dp(25)),
                ("Diagnosa", dp(25)),
                ("Obat", dp(20)),
                ("Tindakan", dp(20)),
                ("Tanggal", dp(20))
            ],
            row_data=row_data
        )

        self.ids.table_area.add_widget(table)

    def show_input_dialog(self):
        if not self.dialog:
            # Box untuk form
            form_content = MDBoxLayout(
                orientation="vertical",
                spacing="12dp",
                size_hint_y=None,
                padding="12dp"
            )
            form_content.bind(minimum_height=form_content.setter("height"))

            # Input fields
            self.nama_pasien_input = MDTextField(
                hint_text="Nama Pasien", mode="rectangle", size_hint_x=1
            )
            self.keluhan_input = MDTextField(
                hint_text="Keluhan Awal", mode="rectangle", size_hint_x=1
            )
            self.diagnosa_input = MDTextField(
                hint_text="Diagnosa Dokter", mode="rectangle", size_hint_x=1
            )
            self.obat_input = MDTextField(
                hint_text="Obat", mode="rectangle", size_hint_x=1
            )
            self.tindakan_input = MDTextField(
                hint_text="Tindakan", mode="rectangle", size_hint_x=1
            )
            self.tanggal_input = MDTextField(
                hint_text="Tanggal (YYYY-MM-DD)", mode="rectangle", size_hint_x=1
            )

            # Tambahkan ke form_content
            for field in [
                self.nama_pasien_input,
                self.keluhan_input,
                self.diagnosa_input,
                self.obat_input,
                self.tindakan_input,
                self.tanggal_input
            ]:
                form_content.add_widget(field)

            # ScrollView
            scroll = ScrollView(size_hint=(1, None), size=(self.width, "400dp"))
            scroll.add_widget(form_content)

            # Dialog
            self.dialog = MDDialog(
                title="Input Rekam Medis",
                type="custom",
                content_cls=scroll,
                buttons=[
                    MDRaisedButton(
                        text="Simpan",
                        md_bg_color=(0.2, 0.6, 0.86, 1),
                        on_release=lambda x: self.save_and_close()
                    ),
                    MDRaisedButton(
                        text="Batal",
                        md_bg_color=(0.75, 0, 0, 1),
                        on_release=lambda x: self.dialog.dismiss()
                    )
                ]
            )
        self.dialog.open()

    def save_and_close(self):
        self.save_rekam_medis()
        self.dialog.dismiss()

    def save_rekam_medis(self):
        new_data = {
            "nama_pasien": self.nama_pasien_input.text,
            "keluhan": self.keluhan_input.text,
            "diagnosa": self.diagnosa_input.text,
            "obat": self.obat_input.text,
            "tindakan": self.tindakan_input.text,
            "tanggal": self.tanggal_input.text
        }

        data = []
        if os.path.exists("rekam_medis_export.json"):
            try:
                with open("rekam_medis_export.json", "r") as f:
                    data = json.load(f)
                    if not isinstance(data, list):
                        data = []
            except:
                data = []

        data.append(new_data)

        with open("rekam_medis_export.json", "w") as f:
            json.dump(data, f, indent=4)

        if os.path.exists("antrean.json"):
            with open("antrean.json", "r") as f:
                antrean = json.load(f)
            for item in antrean:
                if item["pasien"] == new_data["nama_pasien"]:
                    nomor_antrean = item.get("nomor", "")
                    poli = item.get("poli", "")
                    dokter = item.get("dokter", "")
                    item["status"] = "selesai"

            antrean = [item for item in antrean if item["status"] != "selesai"]
            with open("antrean.json", "w") as f:
                json.dump(antrean, f, indent = 2)

        riwayat_file = "riwayat_konsultasi.json"
        if os.path.exists(riwayat_file):
            with open(riwayat_file, "r") as f:
                try:
                    riwayat = json.load(f)
                except: 
                    riwayat = []
        else:
            riwayat = []

        riwayat_baru = {
                "nomor_antrean": nomor_antrean,
                "nama_pasien": new_data["nama_pasien"],
                "poli": poli,
                "dokter": dokter,
                "tanggal": new_data["tanggal"],
                "diagnosa": new_data["diagnosa"],
                "status_pembayaran": "Lunas",
                "resep_obat": new_data["obat"]
            }
        riwayat.append(riwayat_baru)
        with open(riwayat_file, "w") as f:
            json.dump(riwayat, f, indent=2)

        # Tampilkan popup
        Popup(
            title="Sukses",
            content=Label(text="Rekam Medis Disimpan dan Status Selesai"),
            size_hint=(0.6, 0.2)
        ).open()

        self.load_table_data()

        # Kembali ke daftar antrean
        self.manager.get_screen("daftar_antrean").load_antrean_table()
        self.manager.current = "daftar_antrean"

        Popup(
            title="Sukses",
            content=Label(text="Rekam Medis Disimpan"),
            size_hint=(0.6, 0.2)
        ).open()

        self.load_table_data()

    def go_to_pegawai_menu(self):
        self.manager.current = "pegawai_main_menu"