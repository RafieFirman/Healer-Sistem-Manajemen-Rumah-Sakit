from kivy.uix.screenmanager import Screen

class PasienMainScreen(Screen):
    def logout(self):
        self.manager.current = 'Login'