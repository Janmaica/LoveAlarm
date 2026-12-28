
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.image import Image
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.graphics import Color, RoundedRectangle
from kivy.metrics import dp, sp


class LoginScreen(FloatLayout):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        # ==============================
        # BACKGROUND
        # ==============================

        background = Image(
            source="assets/login_screen_bg.png",
            allow_stretch=True,
            keep_ratio=False,
            size_hint=(1, 1),
            pos_hint={"x": 0, "y": 0}
        )

        self.add_widget(background)

        # ==============================
        # LOGIN CARD
        # ==============================

        login_layout = BoxLayout(
            orientation="vertical",
            padding=[dp(28), dp(30)],
            spacing=dp(15),
            size_hint=(0.88, 0.76),
            pos_hint={"center_x": 0.5, "center_y": 0.47}
        )

        # Translucent dark card background
        with login_layout.canvas.before:
            Color(0.075, 0.035, 0.12, 0.88)
            self.card_background = RoundedRectangle(
                pos=login_layout.pos,
                size=login_layout.size,
                radius=[dp(25)]
            )

        login_layout.bind(
            pos=self.update_card,
            size=self.update_card
        )

        # ==============================
        # HEADER
        # ==============================

        welcome = Label(
            text="[b]Welcome, Mi Amor...[/b]",
            markup=True,
            font_size=sp(25),
            color=(1, 0.72, 0.85, 1),
            size_hint_y=None,
            height=dp(48)
        )

        subtitle = Label(
            text="Your love story starts here.",
            font_size=sp(13),
            color=(0.82, 0.72, 0.91, 1),
            size_hint_y=None,
            height=dp(28)
        )

        login_layout.add_widget(welcome)
        login_layout.add_widget(subtitle)

        # ==============================
        # USERNAME FIELD
        # ==============================

        self.username_field = TextInput(
            hint_text="Username",
            hint_text_color=(0.72, 0.65, 0.78, 1),
            foreground_color=(1, 1, 1, 1),
            cursor_color=(1, 0.35, 0.65, 1),
            background_normal="",
            background_active="",
            background_color=(0.18, 0.12, 0.24, 1),
            padding=[dp(17), dp(16)],
            font_size=sp(15),
            size_hint_y=None,
            height=dp(53),
            multiline=False
        )

        # ==============================
        # PASSWORD FIELD
        # ==============================

        self.password_field = TextInput(
            hint_text="Password",
            hint_text_color=(0.72, 0.65, 0.78, 1),
            foreground_color=(1, 1, 1, 1),
            cursor_color=(1, 0.35, 0.65, 1),
            background_normal="",
            background_active="",
            background_color=(0.18, 0.12, 0.24, 1),
            padding=[dp(17), dp(16)],
            font_size=sp(15),
            password=True,
            size_hint_y=None,
            height=dp(53),
            multiline=False
        )

        login_layout.add_widget(self.username_field)
        login_layout.add_widget(self.password_field)

        # ==============================
        # VALIDATION MESSAGE
        # ==============================

        self.message_label = Label(
            text="",
            font_size=sp(12),
            color=(1, 0.4, 0.6, 1),
            size_hint_y=None,
            height=dp(30)
        )

        login_layout.add_widget(self.message_label)

        # ==============================
        # LOGIN BUTTON
        # ==============================

        login_button = Button(
            text="[b]LOG IN[/b]",
            markup=True,
            font_size=sp(16),
            color=(1, 1, 1, 1),
            background_normal="",
            background_down="",
            background_color=(0.91, 0.20, 0.52, 1),
            size_hint_y=None,
            height=dp(55)
        )

        login_button.bind(on_release=self.login)

        login_layout.add_widget(login_button)

        # ==============================
        # FOOTER
        # ==============================

        self.signup_button = Button(
            text="Don't have an account? [color=ff75ad]Create one[/color]",
            markup = True,
            font_size = sp(12),
            color = (0.83, 0.77, 0.89, 1),
            size_hint_y = None,
            height = dp(35),
            background_normal = "", 
            background_color = (0,0,0,0)
        )
        
        login_layout.add_widget(self.signup_button)

        self.add_widget(login_layout)

    # ==============================
    # UPDATE CARD POSITION
    # ==============================

    def update_card(self, instance, value):
        self.card_background.pos = instance.pos
        self.card_background.size = instance.size

    # ==============================
    # YOUR VALIDATION LOGIC
    # ==============================

    def validate_login(self, username, password):
        if username == "" and password == "":
            return "Both fields are required."
        elif username == "":
            return "Username is required."
        elif password == "":
            return "Password is required."
        else:
            return "Ready for authentication"

    # ==============================
    # LOGIN BUTTON ACTION
    # ==============================

    def login(self, instance):
        username = self.username_field.text
        password = self.password_field.text

        result = self.validate_login(username, password)
        self.message_label.text = result

        if result == "Ready for authentication":
            self.message_label.color = (0.35, 1, 0.65, 1)
        else:
            self.message_label.color = (1, 0.4, 0.6, 1)

        print(result)
