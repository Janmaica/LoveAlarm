
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.metrics import dp, sp
from kivy.graphics import Color, RoundedRectangle


class HomeScreen(FloatLayout):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        # ==============================
        # MAIN LAYOUT
        # ==============================

        main_layout = BoxLayout(
            orientation="vertical",
            padding=[dp(22), dp(25)],
            spacing=dp(18)
        )

        self.add_widget(main_layout)

        # ==============================
        # HEADER
        # ==============================

        header = BoxLayout(
            orientation="horizontal",
            size_hint_y=None,
            height=dp(65)
        )

        welcome_layout = BoxLayout(
            orientation="vertical",
            spacing=dp(3)
        )

        welcome_label = Label(
            text="WELCOME BACK",
            font_size=sp(10),
            color=(0.75, 0.65, 0.82, 1),
            halign="left",
            valign="middle"
        )

        username_label = Label(
            text="[b]Hello, Janmaica![/b]",
            markup=True,
            font_size=sp(21),
            color=(1, 0.75, 0.88, 1),
            halign="left",
            valign="middle"
        )

        welcome_layout.add_widget(welcome_label)
        welcome_layout.add_widget(username_label)

        profile = self.create_card(
            "PROFILE",
            (0.28, 0.15, 0.36, 1),
            height=dp(50)
        )

        header.add_widget(welcome_layout)
        header.add_widget(profile)

        main_layout.add_widget(header)

        # ==============================
        # LOVE RADAR
        # ==============================

        radar_card = self.create_card(
            "LOVE RADAR\nDiscover users around you.",
            (0.30, 0.13, 0.38, 1),
            height=dp(160)
        )

        main_layout.add_widget(radar_card)

        # ==============================
        # LOVE ACTIVITY
        # ==============================

        activity_title = Label(
            text="[b]YOUR LOVE ACTIVITY[/b]",
            markup=True,
            font_size=sp(15),
            color=(1, 0.82, 0.92, 1),
            size_hint_y=None,
            height=dp(30),
            halign="left",
            valign="middle"
        )

        main_layout.add_widget(activity_title)

        admirers_card = self.create_card(
            "SECRET ADMIRERS\nNo new activity yet.",
            (0.22, 0.11, 0.29, 1),
            height=dp(100)
        )

        messages_card = self.create_card(
            "MESSAGES\nYour conversations will appear here.",
            (0.22, 0.11, 0.29, 1),
            height=dp(100)
        )

        main_layout.add_widget(admirers_card)
        main_layout.add_widget(messages_card)

        # ==============================
        # BOTTOM NAVIGATION
        # ==============================

        navigation = BoxLayout(
            orientation="horizontal",
            spacing=dp(8),
            size_hint_y=None,
            height=dp(55)
        )

        for name in ["HOME", "RADAR", "MESSAGES", "PROFILE"]:
            nav_item = self.create_card(
                name,
                (0.16, 0.08, 0.22, 1),
                height=dp(55)
            )
            navigation.add_widget(nav_item)

        main_layout.add_widget(navigation)

    # ==============================
    # REUSABLE RECTANGLE CARD
    # ==============================

    def create_card(self, text, color, height):

        card = FloatLayout(
            size_hint_y=None,
            height=height
        )

        with card.canvas.before:
            Color(*color)

            background = RoundedRectangle(
                pos=card.pos,
                size=card.size,
                radius=[dp(18)]
            )

        card.bind(
            pos=lambda instance, value: setattr(
                background, "pos", value
            ),
            size=lambda instance, value: setattr(
                background, "size", value
            )
        )

        label = Label(
            text=text,
            markup=True,
            font_size=sp(13),
            color=(1, 0.88, 0.95, 1),
            halign="center",
            valign="middle"
        )

        card.add_widget(label)

        return card
