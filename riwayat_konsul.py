from kivy.uix.screenmanager import Screen
from kivy.uix.popup import Popup
from kivy.uix.label import Label
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.button import MDRaisedButton
from kivymd.uix.card import MDCard
from kivymd.uix.label import MDLabel
from kivymd.uix.scrollview import MDScrollView
import os
import json

class RiwayatKonsulScreen(Screen):
    def on_enter(self, *args):
        self.load_consultation_history()

    def load_consultation_history(self):
        if os.path.exists("riwayat_konsultasi.json"):
            with open("riwayat_konsultasi.json", "r") as f:
                try:
                    history = json.load(f)
                except:
                    history = []
        else:
            history = []

        self.ids.history_list.clear_widgets()

        for item in history:
            card = MDCard(
                orientation='vertical',
                padding="8dp",
                size_hint=(1, None),
                height="150dp",
                md_bg_color=(1, 1, 1, 1),
                shadow_softness=1,
                elevation=4,
                radius=[12, 12, 12, 12]
            )

            card.add_widget(MDLabel(text=f"Tanggal: {item['tanggal']}", theme_text_color="Primary"))
            card.add_widget(MDLabel(text=f"Dokter: {item.get('dokter', 'N/A')}", theme_text_color="Primary"))
            card.add_widget(MDLabel(text=f"Diagnosa: {item.get('diagnosa', 'N/A')}", theme_text_color="Primary"))
            card.add_widget(MDLabel(text=f"Status Pembayaran: {item.get('status_pembayaran', 'N/A')}", theme_text_color="Primary"))

            btn_resep = MDRaisedButton(
                text="Lihat Resep Obat",
                md_bg_color=(0.2, 0.6, 0.86, 1),
                pos_hint={"center_x": 0.5},
                on_release=lambda instance, resep=item.get('resep_obat', 'N/A'): self.view_resep_obat(resep)
            )
            card.add_widget(btn_resep)

            self.ids.history_list.add_widget(card)

    def view_resep_obat(self, resep):
        popup = Popup(
            title="Resep Obat",
            content=Label(text=resep),
            size_hint=(0.7, 0.4)
        )
        popup.open()

    def go_to_pegawai_menu(self):
        self.root.current = "pegawai_main_menu"
