
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.anchorlayout import AnchorLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.core.window import Window
from kivy.metrics import dp, sp
from kivy.graphics import Color, RoundedRectangle, Line


# Theme colors
BACKGROUND = (0.07, 0.025, 0.10, 1)
PANEL = (0.10, 0.035, 0.14, 1)
PINK = (1, 0.16, 0.57, 1)
LIGHT_PINK = (1, 0.48, 0.75, 1)
PURPLE = (0.72, 0.57, 0.85, 1)
WHITE = (1, 1, 1, 1)


class LoginScreen(FloatLayout):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        Window.clearcolor = BACKGROUND

        # Main background panel
        with self.canvas.before:
            Color(*PANEL)
            self.panel = RoundedRectangle(
                pos=(dp(12), dp(12)),
                size=(Window.width - dp(24), Window.height - dp(24)),
                radius=[dp(22)]
            )

            Color(0.38, 0.12, 0.40, 1)
            self.border = Line(
                rounded_rectangle=(
                    dp(12), dp(12),
                    Window.width - dp(24),
                    Window.height - dp(24),
                    dp(22)
                ),
                width=1
            )

        # Update panel when window size changes
        Window.bind(size=self.update_panel)

        # Main vertical layout
        main_layout = BoxLayout(
            orientation="vertical",
            padding=[dp(22), dp(20), dp(22), dp(15)],
            spacing=dp(9),
            size_hint=(0.94, 0.97),
            pos_hint={"center_x": 0.5, "center_y": 0.5}
        )

        # Decorative hearts
        hearts = FloatLayout(
            size_hint=(1, None),
            height=dp(22)
        )

        heart_positions = [
            ("♥", 0.08, 0.7),
            ("♥", 0.35, 0.2),
            ("♥", 0.72, 0.8),
            ("♥", 0.92, 0.3)
        ]

        for heart, x, y in heart_positions:
            hearts.add_widget(
                Label(
                    text=heart,
                    font_size=sp(12),
                    color=(0.65, 0.08, 0.38, 0.65),
                    size_hint=(None, None),
                    size=(dp(20), dp(20)),
                    pos_hint={"x": x, "y": y}
                )
            )

        main_layout.add_widget(hearts)

        # Glowing heart icon
        heart_icon = Label(
            text="♥",
            font_size=sp(48),
            color=LIGHT_PINK,
            size_hint=(1, None),
            height=dp(65)
        )

        main_layout.add_widget(heart_icon)

        # App title
        title = Label(
            text="♡ LOVE ALARM ♡",
            font_size=sp(29),
            bold=True,
            color=LIGHT_PINK,
            size_hint=(1, None),
            height=dp(42)
        )

        main_layout.add_widget(title)

        # Subtitle
        subtitle = Label(
            text="A little closer to your love story.",
            font_size=sp(12),
            color=PURPLE,
            size_hint=(1, None),
            height=dp(24)
        )

        main_layout.add_widget(subtitle)

        # Login heading
        login_heading = Label(
            text="Log In",
            font_size=sp(26),
            color=WHITE,
            size_hint=(1, None),
            height=dp(43)
        )

        main_layout.add_widget(login_heading)

        # Heart divider
        divider = Label(
            text="━━━━━━━━  ♥  ━━━━━━━━",
            font_size=sp(12),
            color=PINK,
            size_hint=(1, None),
            height=dp(18)
        )

        main_layout.add_widget(divider)

        # Welcome message
        welcome = Label(
            text="Welcome back! Please enter your details.",
            font_size=sp(11),
            color=PURPLE,
            size_hint=(1, None),
            height=dp(27)
        )

        main_layout.add_widget(welcome)

        # Email / Username field
        self.email_input = TextInput(
            hint_text="♙   Email or Username",
            multiline=False,
            font_size=sp(13),
            size_hint=(1, None),
            height=dp(48),
            padding=[dp(15), dp(14)],
            background_normal="",
            background_active="",
            background_color=(0.13, 0.055, 0.19, 1),
            foreground_color=WHITE,
            hint_text_color=PURPLE,
            cursor_color=PINK
        )

        main_layout.add_widget(self.email_input)

        # Password field and visibility button
        password_layout = BoxLayout(
            orientation="horizontal",
            spacing=dp(5),
            size_hint=(1, None),
            height=dp(48)
        )

        self.password_input = TextInput(
            hint_text="♙   Password",
            password=True,
            multiline=False,
            font_size=sp(13),
            size_hint=(1, 1),
            padding=[dp(15), dp(14)],
            background_normal="",
            background_active="",
            background_color=(0.13, 0.055, 0.19, 1),
            foreground_color=WHITE,
            hint_text_color=PURPLE,
            cursor_color=PINK
        )

        self.password_toggle = Button(
            text="◉",
            font_size=sp(18),
            size_hint=(None, 1),
            width=dp(48),
            background_normal="",
            background_color=(0.13, 0.055, 0.19, 1),
            color=PURPLE
        )

        self.password_toggle.bind(
            on_release=self.toggle_password
        )

        password_layout.add_widget(self.password_input)
        password_layout.add_widget(self.password_toggle)

        main_layout.add_widget(password_layout)

        # Forgot password
        forgot_layout = AnchorLayout(
            anchor_x="right",
            anchor_y="center",
            size_hint=(1, None),
            height=dp(27)
        )

        forgot_button = Button(
            text="Forgot Password?",
            font_size=sp(11),
            color=LIGHT_PINK,
            size_hint=(None, 1),
            width=dp(125),
            background_normal="",
            background_color=(0, 0, 0, 0)
        )

        forgot_layout.add_widget(forgot_button)
        main_layout.add_widget(forgot_layout)

        # Login button
        login_button = Button(
            text="♥   LOG IN",
            font_size=sp(15),
            bold=True,
            size_hint=(1, None),
            height=dp(48),
            background_normal="",
            background_color=PINK,
            color=WHITE
        )

        login_button.bind(on_release=self.login)

        main_layout.add_widget(login_button)

        # OR divider
        or_label = Label(
            text="──────────   OR   ──────────",
            font_size=sp(11),
            color=PURPLE,
            size_hint=(1, None),
            height=dp(30)
        )

        main_layout.add_widget(or_label)

        # Social login buttons
        social_layout = BoxLayout(
            orientation="horizontal",
            spacing=dp(22),
            size_hint=(None, None),
            size=(dp(180), dp(48)),
            pos_hint={"center_x": 0.5}
        )

        social_buttons = [
            ("G", (0.95, 0.25, 0.25, 1)),
            ("f", (0.25, 0.50, 0.95, 1)),
            ("●", WHITE)
        ]

        for symbol, color in social_buttons:
            social_button = Button(
                text=symbol,
                font_size=sp(20),
                bold=True,
                color=color,
                background_normal="",
                background_color=(0.13, 0.055, 0.19, 1)
            )
            social_layout.add_widget(social_button)

        social_container = AnchorLayout(
            anchor_x="center",
            anchor_y="center",
            size_hint=(1, None),
            height=dp(52)
        )

        social_container.add_widget(social_layout)
        main_layout.add_widget(social_container)

        # Create account footer
        footer = Label(
            text="Don't have an account? [color=ff4c9a]Create one[/color]",
            markup=True,
            font_size=sp(11),
            color=PURPLE,
            size_hint=(1, None),
            height=dp(30)
        )

        main_layout.add_widget(footer)

        # Add main layout to the screen
        self.add_widget(main_layout)

    def update_panel(self, instance, size):
        self.panel.size = (
            size[0] - dp(24),
            size[1] - dp(24)
        )

        self.border.rounded_rectangle = (
            dp(12), dp(12),
            size[0] - dp(24),
            size[1] - dp(24),
            dp(22)
        )

    def toggle_password(self, instance):
        self.password_input.password = (
            not self.password_input.password
        )

    def login(self, instance):
        print("Login button clicked!")
        print("Username:", self.email_input.text)
        print("Password entered:", bool(self.password_input.text))