import json
import os
from kivy.uix.screenmanager import Screen
from kivymd.uix.datatables import MDDataTable
from kivy.metrics import dp
from kivymd.uix.snackbar import Snackbar
from kivy.uix.popup import Popup
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView

JADWAL_FILE = "jadwal.json"

class JadwalScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.schedules = []  # List of dicts
        self.table = None
        self.load_schedules()

    def load_schedules(self):
        if os.path.exists(JADWAL_FILE):
            with open(JADWAL_FILE, "r") as f:
                self.schedules = json.load(f)
        else:
            self.schedules = []

    def save_schedules(self):
        with open(JADWAL_FILE, "w") as f:
            json.dump(self.schedules, f, indent=4)

    def on_pre_enter(self):
        self.create_table()

    def create_table(self):
        self.ids.table_box.clear_widgets()

        row_data = []
        for i, sched in enumerate(self.schedules):
            row_data.append((
                str(i + 1),
                sched["dokter"],
                sched["hari"],
                sched["jam"],
                str(sched["slot"])
            ))

        self.table = MDDataTable(
            size_hint=(1, 1),
            column_data=[
                ("No", dp(30)),
                ("Dokter", dp(40)),
                ("Hari", dp(30)),
                ("Jam", dp(30)),
                ("Slot", dp(30)),
            ],
            row_data=row_data,
        )
        self.table.bind(on_row_press=self.on_row_press)
        scroll = ScrollView(size_hint=(1, 1))
        scroll.add_widget(self.table)
        self.ids.table_box.add_widget(scroll)

    def on_row_press(self, instance_table, instance_row):
        index = int(instance_row.text.split()[0]) - 1  # Ambil dari kolom No
        self.open_schedule_options(index)

    def open_add_schedule_popup(self):
        content = BoxLayout(orientation='vertical', spacing=10, padding=10)
        doctor_input = TextInput(hint_text="Nama Dokter")
        day_input = TextInput(hint_text="Hari (Senin/Jumat)")
        time_input = TextInput(hint_text="Jam (HH:MM)")
        slot_input = TextInput(hint_text="Slot Maksimum", input_type="number")

        content.add_widget(doctor_input)
        content.add_widget(day_input)
        content.add_widget(time_input)
        content.add_widget(slot_input)

        btn_layout = BoxLayout(size_hint_y=None, height=44, spacing=10)
        btn_add = Button(text='Tambah')
        btn_close = Button(text='Kembali')

        btn_layout.add_widget(btn_add)
        btn_layout.add_widget(btn_close)
        content.add_widget(btn_layout)

        popup = Popup(title="Tambah Jadwal", content=content, size_hint=(0.8, 0.7))
        btn_add.bind(on_press=lambda x: self.add_schedule(
            doctor_input.text, day_input.text, time_input.text, slot_input.text, popup
        ))
        btn_close.bind(on_press=popup.dismiss)
        popup.open()

    def add_schedule(self, doctor, day, time, slot, popup):
        if not doctor or not day or not time or not slot:
            Snackbar(text="Semua field harus diisi").open()
            return
        try:
            slot = int(slot)
        except ValueError:
            Snackbar(text="Slot harus berupa angka").open()
            return

        self.schedules.append({
            "dokter": doctor,
            "hari": day,
            "jam": time,
            "slot": slot
        })
        self.save_schedules()
        popup.dismiss()
        Snackbar(text="Jadwal ditambahkan").open()
        self.create_table()

    def open_schedule_options(self, index):
        content = BoxLayout(orientation="vertical", spacing=10, padding=10)
        update_input = TextInput(hint_text="Slot Baru", input_type="number")
        content.add_widget(update_input)

        btn_update = Button(text="Update Slot", size_hint_y=None, height=44)
        btn_delete = Button(text="Hapus Jadwal", size_hint_y=None, height=44)

        content.add_widget(btn_update)
        content.add_widget(btn_delete)

        popup = Popup(title="Kelola Jadwal", content=content, size_hint=(0.7, 0.6))

        btn_update.bind(on_press=lambda x: self.update_slot(index, update_input.text, popup))
        btn_delete.bind(on_press=lambda x: self.confirm_delete_schedule(index, popup))

        popup.open()

    def update_slot(self, index, new_slot, popup):
        if index < 0 or index >= len(self.schedules):
            Snackbar(text="Index tidak valid").open()
            popup.dismiss()
            return
        try:
            new_slot = int(new_slot)
            self.schedules[index]['slot'] = new_slot
            self.save_schedules()
            Snackbar(text="Slot diperbarui").open()
            self.create_table()
            popup.dismiss()
        except ValueError:
            Snackbar(text="Slot harus angka").open()

    def confirm_delete_schedule(self, index, parent_popup):
        parent_popup.dismiss()
        confirm_popup = Popup(
            title="Konfirmasi Hapus",
            size_hint=(0.6, 0.4),
        )
        content = BoxLayout(orientation="vertical", spacing=10, padding=10)
        content.add_widget(Button(text="Yakin hapus jadwal ini?", size_hint_y=None, height=44, disabled=True))

        btn_yes = Button(text="Ya", size_hint_y=None, height=44)
        btn_no = Button(text="Tidak", size_hint_y=None, height=44)

        btn_layout = BoxLayout(spacing=10, size_hint_y=None, height=44)
        btn_layout.add_widget(btn_yes)
        btn_layout.add_widget(btn_no)

        content.add_widget(btn_layout)
        confirm_popup.content = content

        btn_yes.bind(on_press=lambda x: self.delete_schedule(index, confirm_popup))
        btn_no.bind(on_press=confirm_popup.dismiss)

        confirm_popup.open()

    def delete_schedule(self, index, popup):
        if index < 0 or index >= len(self.schedules):
            Snackbar(text="Index tidak valid").open()
            popup.dismiss()
            return
        self.schedules.pop(index)
        self.save_schedules()
        Snackbar(text="Jadwal dihapus").open()
        self.create_table()
        popup.dismiss()

    def go_to_pegawai_menu(self):
        self.manager.current = "pegawai_main_menu"
