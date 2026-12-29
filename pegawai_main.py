from kivy.uix.screenmanager import Screen

class PegawaiMainScreen(Screen):
    def logout(self):
        self.manager.current = 'Login'
