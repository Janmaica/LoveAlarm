
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.core.window import Window

Window.clearcolor = (0.13, 0.08, 0.17, 1)


class LoginScreen(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.orientation = "vertical"
        self.padding = 30
        self.spacing = 15

        # App title
        app_title = Label(
            text="♥ LOVE ALARM",
            font_size=32,
            bold=True,
            color=(1, 0.65, 0.82, 1),
            size_hint=(1, 0.8)
        )

        subtitle = Label(
            text="A little closer to your love story.",
            color=(0.8, 0.7, 1, 1),
            size_hint=(1, 0.4)
        )

        # Login heading
        login_text = Label(
            text="Welcome Back!",
            font_size=24,
            bold=True,
            color=(1, 1, 1, 1),
            size_hint=(1, 0.6)
        )

        # Email input
        email_input = TextInput(
            hint_text="Email or Username",
            multiline=False,
            size_hint=(0.9, None),
            height=50,
            pos_hint={"center_x": 0.5},
            padding=[15, 15],
        )

        # Password input
        password_input = TextInput(
            hint_text="Password",
            password=True,
            multiline=False,
            size_hint=(0.9, None),
            height=50,
            pos_hint={"center_x": 0.5},
            padding=[15, 15],
        )

        # Forgot password
        forgot_password = Label(
            text="[u]Forgot Password?[/u]",
            markup=True,
            color=(0.8, 0.7, 1, 1),
            size_hint=(1, 0.4)
        )

        # Login button
        login_button = Button(
            text="LOGIN",
            background_color=(1, 0.2, 0.5, 1),
            background_normal="",
            color=(1, 1, 1, 1),
            font_size=18,
            bold=True,
            size_hint=(0.9, None),
            height=50,
            pos_hint={"center_x": 0.5}
        )

        # Create account
        signup_text = Label(
            text="Don't have an account? Create one.",
            color=(0.8, 0.7, 1, 1),
            size_hint=(1, 0.5)
        )

        # Add widgets to the screen
        self.add_widget(app_title)
        self.add_widget(subtitle)
        self.add_widget(login_text)
        self.add_widget(email_input)
        self.add_widget(password_input)
        self.add_widget(forgot_password)
        self.add_widget(login_button)
        self.add_widget(signup_text) 