# from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.lang import Builder
from kivymd.app import MDApp
from kivy.utils import get_color_from_hex


# Import all screen classes
from login_screen import LoginScreen
from pasien_main import PasienMainScreen
from daftar_poli import DaftarPoliScreen
from daftar_konsul import DaftarKonsulScreen
from riwayat_konsul import RiwayatKonsulScreen
from pegawai_main import PegawaiMainScreen
from daftar_antrean import DaftarAntreanScreen
from jadwal_screen import JadwalScreen
from rekam_medis import RekamMedisScreen

# Load the Kivy language file (KV file)
Builder.load_file('manajemen_rs.kv')

class ManajemenRSApp(MDApp):
    def build(self):
        sm = ScreenManager()
        # Add all screens to the ScreenManager
        sm.add_widget(LoginScreen(name='Login'))
        sm.add_widget(PasienMainScreen(name='pasien_main_menu'))
        sm.add_widget(DaftarPoliScreen(name='daftar_poli'))
        sm.add_widget(DaftarKonsulScreen(name='daftar_konsultasi'))
        sm.add_widget(RiwayatKonsulScreen(name='riwayat_konsultasi'))
        sm.add_widget(PegawaiMainScreen(name='pegawai_main_menu'))
        sm.add_widget(DaftarAntreanScreen(name='daftar_antrean'))
        sm.add_widget(JadwalScreen(name='kelola_jadwal'))
        sm.add_widget(RekamMedisScreen(name='rekam_medis'))
        return sm
    
    def go_to_pasien_main_menu(self):
        self.root.current = 'pasien_main_menu'

    def go_to_pegawai_menu(self):
        self.root.current = "pegawai_main_menu"

if __name__ == '__main__':
    ManajemenRSApp().run()