from kivy.app import App
from kivy.core.window import Window
from kivy.config import Config
from kivy.uix.screenmanager import ScreenManager, Screen, SlideTransition

from login_screen import LoginScreen
from signup_screen import SignupScreen

class LoveAlarmApp(App):

    def build(self):
        self.title = "Love Alarm"

        Window.size = (400, 700)

        # Create ScreenManager
        screen_manager = ScreenManager(
            transition=SlideTransition()
        )

        # Create Login Screen
        login_screen = LoginScreen()
        login_page = Screen(name="login")
        login_page.add_widget(login_screen)

        # Create Signup Screen
        signup_screen = SignupScreen()
        signup_page = Screen(name="signup")
        signup_page.add_widget(signup_screen)

        # Add screens to ScreenManager
        screen_manager.add_widget(login_page)
        screen_manager.add_widget(signup_page)

        # Login -> Signup
        login_screen.signup_button.bind(
            on_release=lambda instance: setattr(
                screen_manager, "current", "signup"
            )
        )

        # Signup -> Login
        signup_screen.signup_button.bind(
            on_release=lambda instance: setattr(
                screen_manager, "current", "login"
            )
        )

        return screen_manager
if __name__ == "__main__":
    LoveAlarmApp().run()