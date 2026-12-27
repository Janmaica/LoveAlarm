
from kivy.app import App
from kivy.core.window import Window
from kivy.config import Config
from login_screen import LoginScreen

Config.set('graphics', 'width', '400')
Config.set('graphics', 'height', '850')
Config.set('graphics', 'resizable', '0')

class LoveAlarmApp(App):

    def build(self):
        self.title = "Love Alarm"

        Window.size = (400, 700)

        return LoginScreen()


if __name__ == "__main__":
    LoveAlarmApp().run()