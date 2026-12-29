
from kivy.app import App
from kivy.core.window import Window
from kivy.uix.screenmanager import ScreenManager, Screen, SlideTransition

from login_screen import LoginScreen
from signup_screen import SignupScreen
from home_screen import HomeScreen


class LoveAlarmApp(App):

    def build(self):
        self.title = "Love Alarm"

        Window.size = (400, 700)

        # ==============================
        # SCREEN MANAGER
        # ==============================

        screen_manager = ScreenManager(
            transition=SlideTransition()
        )

        # ==============================
        # CREATE SCREENS
        # ==============================

        login_screen = LoginScreen()
        signup_screen = SignupScreen()
        home_screen = HomeScreen()

        # ==============================
        # REGISTER SCREENS
        # ==============================

        login_page = Screen(name="login")
        login_page.add_widget(login_screen)

        signup_page = Screen(name="signup")
        signup_page.add_widget(signup_screen)

        home_page = Screen(name="home")
        home_page.add_widget(home_screen)

        screen_manager.add_widget(login_page)
        screen_manager.add_widget(signup_page)
        screen_manager.add_widget(home_page)

        # ==============================
        # LOGIN -> SIGNUP
        # ==============================

        login_screen.signup_button.bind(
            on_release=lambda instance: setattr(
                screen_manager, "current", "signup"
            )
        )

        # ==============================
        # SIGNUP -> LOGIN
        # ==============================

        signup_screen.login_button.bind(
            on_release=lambda instance: setattr(
                screen_manager, "current", "login"
            )
        )

        # ==============================
        # LOGIN -> HOME
        # ==============================

        login_screen.login_button.bind(
            on_release=lambda instance: self.handle_login(
                login_screen, screen_manager
            )
        )

        return screen_manager

    # ==============================
    # HANDLE LOGIN
    # ==============================

    def handle_login(self, login_screen, screen_manager):

        username = login_screen.username_field.text
        password = login_screen.password_field.text

        result = login_screen.validate_login(username, password)

        login_screen.message_label.text = result

        if result == "Ready for authentication":

            login_screen.message_label.color = (0.35, 1, 0.65, 1)

            # Temporary navigation for UI testing
            screen_manager.current = "home"

        else:
            login_screen.message_label.color = (1, 0.4, 0.6, 1)


if __name__ == "__main__":
    LoveAlarmApp().run()
