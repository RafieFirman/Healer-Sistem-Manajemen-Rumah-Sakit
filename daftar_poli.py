from kivy.uix.screenmanager import Screen
from kivymd.uix.list import OneLineListItem
from kivymd.uix.datatables import MDDataTable
from kivy.metrics import dp
from kivymd.uix.label import MDLabel
from kivy.uix.boxlayout import BoxLayout


class DaftarPoliScreen(Screen):
    def __init__(self, **kwargs):
        super(DaftarPoliScreen, self).__init__(**kwargs)
        self.all_doctors = []
        self.filtered_doctors = []

    def on_enter(self, *args):
        if not self.all_doctors:
            self.load_doctor_list()
        self.ids.search_input.text = ""
        self.update_doctor_list_display(self.all_doctors)

    def load_doctor_list(self):
        self.all_doctors = [
            {"nama": "Dr. Budi Santoso", "spesialisasi": "Umum", "jadwal": "Senin 09:00-12:00", "slot_tersisa": 5},
            {"nama": "Dr. Ani Wijaya", "spesialisasi": "Gigi", "jadwal": "Selasa 14:00-17:00", "slot_tersisa": 3},
            {"nama": "Dr. Citra Lestari", "spesialisasi": "Anak", "jadwal": "Rabu 08:00-11:00", "slot_tersisa": 7},
            {"nama": "Dr. Budi Hartono", "spesialisasi": "Kulit", "jadwal": "Kamis 10:00-13:00", "slot_tersisa": 4},
            {"nama": "Dr. Dina Putri", "spesialisasi": "Gigi", "jadwal": "Jumat 13:00-16:00", "slot_tersisa": 2},
            {"nama": "Dr. Endang Sari", "spesialisasi": "Umum", "jadwal": "Senin 13:00-16:00", "slot_tersisa": 6},
        ]

    def group_doctors_by_specialty(self, doctors):
        grouped = {}
        for doctor in doctors:
            spec = doctor["spesialisasi"]
            if spec not in grouped:
                grouped[spec] = []
            grouped[spec].append(doctor)
        return grouped

    def update_doctor_list_display(self, doctors_list):
        self.filtered_doctors = doctors_list
        container = self.ids.doctor_table_container
        container.clear_widgets()

        if not doctors_list:
            container.add_widget(OneLineListItem(text="Tidak ada dokter yang ditemukan."))
            return

        grouped = self.group_doctors_by_specialty(doctors_list)

        for spesialisasi, doctors in grouped.items():
            # Tambahkan judul spesialisasi
            container.add_widget(
                MDLabel(
                    text=f"[b]{spesialisasi.upper()}[/b]",
                    markup=True,
                    size_hint_y=None,
                    height=dp(30),
                    halign="left"
                )
            )

            table = MDDataTable(
                size_hint=(1, None),
                height=dp(180),
                use_pagination=False,
                column_data=[
                    ("[b]Nama Dokter[/b]", dp(40)),
                    ("[b]Jadwal[/b]", dp(40)),
                    ("[b]Slot[/b]", dp(20)),
                ],
                row_data=[
                    (d["nama"], d["jadwal"], str(d["slot_tersisa"]))
                    for d in doctors
                ],
            )
            table.bind(on_row_press=self.on_row_press)
            container.add_widget(table)

    def on_row_press(self, instance_table, instance_row):
        index = instance_row.index
        # Cari dokter dari baris yang diklik (loop dari semua spesialisasi)
        all_displayed_doctors = []
        grouped = self.group_doctors_by_specialty(self.filtered_doctors)
        for dokter_list in grouped.values():
            all_displayed_doctors.extend(dokter_list)

        if 0 <= index < len(all_displayed_doctors):
            dokter = all_displayed_doctors[index]
            self.show_doctor_detail(dokter)

    def show_doctor_detail(self, doctor):
        print(f"Detail dokter: {doctor['nama']} - {doctor['spesialisasi']}")

    def search_doctor(self, query):
        query = query.lower().strip()

        if not query:
            self.update_doctor_list_display(self.all_doctors)
            return

        results = [
            doctor for doctor in self.all_doctors
            if query in doctor['nama'].lower() or query in doctor['spesialisasi'].lower()
        ]
        self.update_doctor_list_display(results)


