
from kivy.app import App
from kivy.core.window import Window

from login_screen import LoginScreen

class LoveAlarmApp(App):

    def build(self):
        self.title = "Love Alarm"

        Window.size = (400, 700)

        return LoginScreen()


if __name__ == "__main__":
    LoveAlarmApp().run()