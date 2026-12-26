
from kivy.app import App
from kivy.core.window import Window

from login_screen import LoginScreen


# Application window settings
Window.clearcolor = (0.13, 0.08, 0.17, 1)
Window.size = (400, 700)


class LoveAlarmApp(App):

    def build(self):
        self.title = "Love Alarm"

        # Display the login screen
        return LoginScreen()


if __name__ == "__main__":
    LoveAlarmApp().run()
