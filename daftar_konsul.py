from kivy.uix.screenmanager import Screen
from kivy.uix.popup import Popup
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.boxlayout import BoxLayout
from datetime import datetime
from kivymd.uix.menu import MDDropdownMenu
import os
import json

class DaftarKonsulScreen(Screen):
    def __init__(self, **kwargs):
        super(DaftarKonsulScreen, self).__init__(**kwargs)
        self.slot_data = {}
        self.poli_menu = None
        self.time_menu = None

    def on_pre_enter(self):
        # Inisialisasi dropdown untuk Poli
        self.poli_menu = MDDropdownMenu(
            caller=self.ids.poli_spinner,
            items=[
                {"text": "Poli Umum", "on_release": lambda x="Poli Umum": self.set_poli(x)},
                {"text": "Poli Gigi", "on_release": lambda x="Poli Gigi": self.set_poli(x)},
                {"text": "Poli Anak", "on_release": lambda x="Poli Anak": self.set_poli(x)},
                {"text": "Poli Kulit", "on_release": lambda x="Poli Kulit": self.set_poli(x)},
            ],
            width_mult=4,
        )

        # Inisialisasi dropdown untuk Jam
        self.time_menu = MDDropdownMenu(
            caller=self.ids.time_spinner,
            items=[
                {"text": "08:00", "on_release": lambda x="08:00": self.set_time(x)},
                {"text": "09:00", "on_release": lambda x="09:00": self.set_time(x)},
                {"text": "10:00", "on_release": lambda x="10:00": self.set_time(x)},
                {"text": "11:00", "on_release": lambda x="11:00": self.set_time(x)},
                {"text": "13:00", "on_release": lambda x="13:00": self.set_time(x)},
                {"text": "14:00", "on_release": lambda x="14:00": self.set_time(x)},
            ],
            width_mult=4,
        )

    def open_poli_menu(self):
        if self.poli_menu:
            self.poli_menu.open()

    def open_time_menu(self):
        if self.time_menu:
            self.time_menu.open()

    def set_poli(self, text):
        self.ids.poli_spinner.text = text
        self.poli_menu.dismiss()

    def set_time(self, text):
        self.ids.time_spinner.text = text
        self.time_menu.dismiss()

    def confirm_consultation(self):
        selected_poli = self.ids.poli_spinner.text
        keluhan = self.ids.keluhan_input.text
        selected_date = self.ids.date_input.text.strip()
        selected_time = self.ids.time_spinner.text

        if not selected_poli or selected_poli == "Pilih Poli":
            self.show_popup("Error", "Silakan pilih poli.")
            return
        if not keluhan:
            self.show_popup("Error", "Silakan isi keluhan.")
            return
        if not selected_date:
            self.show_popup("Error", "Silakan isi tanggal konsultasi.")
            return

        try:
            datetime.strptime(selected_date, "%Y-%m-%d")
        except ValueError:
            self.show_popup("Error", "Format tanggal tidak valid. Gunakan YYYY-MM-DD.")
            return

        if not selected_time or selected_time == "Pilih Jam":
            self.show_popup("Error", "Silakan pilih jam konsultasi.")
            return

        key = f"{selected_date}|{selected_poli}|{selected_time}"
        current_count = self.slot_data.get(key, 0)

        if current_count >= 5:
            self.show_popup("Slot Penuh", "Maaf, slot konsultasi untuk waktu ini sudah penuh.")
        else:
            self.slot_data[key] = current_count + 1
            nomor_antrean = f"{selected_poli[0].upper()}{current_count+1:03d}"

            antrean_file = 'antrean.json'
            if os.path.exists(antrean_file):
                with open(antrean_file, 'r') as f:
                    try:
                        antrean_data = json.load(f)
                    except json.JSONDecodeError:
                        antrean_data = []
            else:
                antrean_data = []

            antrean_baru = {
                "nomor": nomor_antrean,
                "pasien": self.ids.nama_pasien_input.text.strip(),  # Pastikan ada input nama pasien
                "poli": selected_poli.replace("Poli ", ""),
                "tanggal": selected_date,
                "status": "Menunggu"
            }
            antrean_data.append(antrean_baru)

            with open(antrean_file, 'w') as f:
                json.dump(antrean_data, f, indent=2)

            content = BoxLayout(orientation='vertical', spacing=10)
            content.add_widget(Label(
                text=f"Konfirmasi Konsultasi:\nPoli: {selected_poli}\nTanggal: {selected_date}\nJam: {selected_time}\nKeluhan: {keluhan}\nNomor Antrean: {nomor_antrean}"
            ))
            btn_close = Button(text='OK', size_hint_y=None, height=44)
            content.add_widget(btn_close)
            popup = Popup(title='Konfirmasi Berhasil', content=content, size_hint=(0.8, 0.6))
            btn_close.bind(on_press=popup.dismiss)
            popup.open()

    def show_popup(self, title, message):
        content = BoxLayout(orientation='vertical', spacing=10)
        content.add_widget(Label(text=message))
        btn_close = Button(text='OK', size_hint_y=None, height=44)
        content.add_widget(btn_close)
        popup = Popup(title=title, content=content, size_hint=(0.7, 0.4))
        btn_close.bind(on_press=popup.dismiss)
        popup.open()
