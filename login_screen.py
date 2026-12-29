import json
import os
import hashlib
from kivy.uix.screenmanager import Screen
from kivy.uix.popup import Popup
from kivy.uix.label import Label

class LoginScreen(Screen):
    def hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()

    def create_account(self, username, password, role):
        if not username or not password or role == "Pilih Role":
            self.show_popup("Input Error", "Semua field harus diisi")
            return

        account_file = 'accounts.json'
        if os.path.exists(account_file):
            with open(account_file, 'r') as f:
                try:
                    accounts = json.load(f)
                except json.JSONDecodeError:
                    accounts = {}
        else:
            accounts = {}

        if username in accounts:
            self.show_popup("Akun Sudah Ada", "Username sudah digunakan")
            return

        accounts[username] = {
            'password': self.hash_password(password),
            'role': role
        }

        with open(account_file, 'w') as f:
            json.dump(accounts, f)

        self.show_popup("Berhasil", "Akun berhasil dibuat")
        self.navigate_to_role(role)

    def login(self, username, password):
        if not username or not password:
            self.show_popup("Input Error", "Masukkan username dan password")
            return

        account_file = 'accounts.json'
        if not os.path.exists(account_file):
            self.show_popup("Login Gagal", "Tidak ada akun yang ditemukan")
            return

        with open(account_file, 'r') as f:
            try:
                accounts = json.load(f)
            except json.JSONDecodeError:
                accounts = {}

        hashed_password = self.hash_password(password)

        if username not in accounts or accounts[username]['password'] != hashed_password:
            self.show_popup("Login Gagal", "Username atau password salah")
            return

        role = accounts[username]['role']
        self.navigate_to_role(role)

    def navigate_to_role(self, role):
        if role == 'pasien':
            self.manager.current = 'pasien_main_menu'
        elif role == 'pegawai RS':
            self.manager.current = 'pegawai_main_menu'
        else:
            self.show_popup("Error", "Role tidak dikenal")

    def show_popup(self, title, message):
        popup = Popup(title=title,
        content=Label(text=message),
        size_hint=(0.6, 0.2))
        popup.open()
