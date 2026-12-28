
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.image import Image
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView
from kivy.metrics import dp, sp
from kivy.graphics import Color, RoundedRectangle
    

class SignupScreen(FloatLayout):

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
        # SCROLL VIEW
        # ==============================

        scroll = ScrollView(
            size_hint=(0.90, 0.90),
            pos_hint={"center_x": 0.5, "center_y": 0.48},
            do_scroll_x=False,
            bar_width=dp(3),
            bar_color=(1, 0.3, 0.65, 0.7),
            bar_inactive_color=(1, 0.3, 0.65, 0.2)
        )

        # ==============================
        # REGISTRATION CARD
        # ==============================

        registration_layout = BoxLayout(
            orientation="vertical",
            padding=[dp(27), dp(25)],
            spacing=dp(13),
            size_hint_y=None
        )

        registration_layout.bind(
            minimum_height=registration_layout.setter("height")
        )

        with registration_layout.canvas.before:
            Color(0.075, 0.035, 0.12, 0.91)
            self.card_background = RoundedRectangle(
                pos=registration_layout.pos,
                size=registration_layout.size,
                radius=[dp(25)]
            )

        registration_layout.bind(
            pos=self.update_card,
            size=self.update_card
        )

        # ==============================
        # HEADER
        # ==============================

        title = Label(
            text="[b]LOVE ALARM[/b]",
            markup=True,
            font_size=sp(27),
            color=(1, 0.55, 0.78, 1),
            size_hint_y=None,
            height=dp(45)
        )

        subtitle = Label(
            text="Create your account",
            font_size=sp(17),
            color=(1, 0.85, 0.93, 1),
            size_hint_y=None,
            height=dp(30)
        )

        description = Label(
            text="Your love story begins with a hello.",
            font_size=sp(12),
            color=(0.76, 0.68, 0.84, 1),
            size_hint_y=None,
            height=dp(25)
        )

        registration_layout.add_widget(title)
        registration_layout.add_widget(subtitle)
        registration_layout.add_widget(description)

        # ==============================
        # INPUT FIELD STYLE
        # ==============================

        field_style = {
            "hint_text_color": (0.72, 0.65, 0.78, 1),
            "foreground_color": (1, 1, 1, 1),
            "cursor_color": (1, 0.35, 0.65, 1),
            "background_normal": "",
            "background_active": "",
            "background_color": (0.18, 0.12, 0.24, 1),
            "padding": [dp(16), dp(14)],
            "font_size": sp(14),
            "size_hint_y": None,
            "height": dp(49),
            "multiline": False
        }

        # ==============================
        # REGISTRATION FIELDS
        # ==============================

        self.fullname_field = TextInput(
            hint_text="Full Name",
            **field_style
        )

        self.username_field = TextInput(
            hint_text="Username",
            **field_style
        )

        self.email_address_field = TextInput(
            hint_text="Email Address",
            **field_style
        )

        self.password_field = TextInput(
            hint_text="Create Password",
            password=True,
            **field_style
        )

        self.confirm_password_field = TextInput(
            hint_text="Confirm Password",
            password=True,
            **field_style
        )

        registration_layout.add_widget(self.fullname_field)
        registration_layout.add_widget(self.username_field)
        registration_layout.add_widget(self.email_address_field)
        registration_layout.add_widget(self.password_field)
        registration_layout.add_widget(self.confirm_password_field)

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

        registration_layout.add_widget(self.message_label)

        # ==============================
        # CREATE ACCOUNT BUTTON
        # ==============================

        self.create_account_button = Button(
            text="[b]CREATE ACCOUNT[/b]",
            markup=True,
            font_size=sp(15),
            color=(1, 1, 1, 1),
            background_normal="",
            background_down="",
            background_color=(0.91, 0.20, 0.52, 1),
            size_hint_y=None,
            height=dp(53)
        )

        self.create_account_button.bind(
            on_release=self.register
        )

        registration_layout.add_widget(self.create_account_button)

        # ==============================
        # FOOTER
        # ==============================

        self.login_button = Button(
            text="Already have an account? [color=ff75ad]Log In[/color]",
            markup=True,
            font_size=sp(12),
            color=(0.83, 0.77, 0.89, 1),
            size_hint_y=None,
            height=dp(35),
            background_normal="",
            background_color=(0, 0, 0, 0)
        )

        registration_layout.add_widget(self.login_button)

        # ==============================
        # ADD WIDGETS
        # ==============================

        scroll.add_widget(registration_layout)
        self.add_widget(scroll)

    # ==============================
    # CARD BACKGROUND UPDATE
    # ==============================

    def update_card(self, instance, value):
        self.card_background.pos = instance.pos
        self.card_background.size = instance.size

    # ==============================
    # REGISTRATION VALIDATION
    # ==============================

    def validate_registration(
        self, fullname, username, email, password, confirm_password
    ):

        if not fullname.strip() or not username.strip() or not email.strip() or not password or not confirm_password:
            return "All fields are required."

        elif not fullname.strip():
            return "Full name is required."

        elif not username.strip():
            return "Username is required."

        elif not email.strip():
            return "Email is required."

        elif not password:
            return "Password is required."

        elif not confirm_password:
            return "Please confirm your password."

        else:
            return "Ready for Registration"

    # ==============================
    # REGISTER BUTTON FUNCTION
    # ==============================

    def register(self, instance):

        fullname = self.fullname_field.text
        username = self.username_field.text
        email = self.email_address_field.text
        password = self.password_field.text
        confirm_password = self.confirm_password_field.text

        result = self.validate_registration(
            fullname,
            username,
            email,
            password,
            confirm_password
        )

        self.message_label.text = result

        if result == "Ready for Registration":
            self.message_label.color = (0.35, 1, 0.65, 1)
        else:
            self.message_label.color = (1, 0.4, 0.6, 1)

        print(result)
