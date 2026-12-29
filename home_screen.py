from kivy.uix.floatlayout import FloatLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.metrics import dp, sp
from kivy.graphics import Color, RoundedRectangle

class HomeScreen(FloatLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        
        main_layout = BoxLayout(
            orientation = "vertical",
            padding = [dp(22), dp(25)],
            spacing = dp(18)
        )
        
        self.add_widget(main_layout)
        
        #HEADER
        
        header = BoxLayout(
            orientation = "horizontal",
            size_hint_y = None,
            height = dp(65)
        )
        
        welcome_layout = BoxLayout(
            orientation = "vertical",
            spacing = dp(3)
        )
        
        welcome_label = Label(
            text = "WELCOME BACK",
            font_size = sp(10),
            color = (0.75, 0.65, 0.82, 1),
            halign = "left",
            valign = "middle"
        )
        
        username_label = Label(
            text = "[b]Hello, Janmaica![/b]",
            markup = True, 
            font_size = sp(21),
            color = (1, 0.75, 0.88, 1),
            halign = "left",
            valign = "middle"
        )
        
        welcome_layout.add_widget(welcome_label)
        welcome_layout.add_widget(username_label)
        
        profile = self.create_card(
            "PROFILE",
            (0.28, 0.15, 0.36, 1),
            height = dp(50)
        )
        
        header.add_widget(welcome_layout)
        header.add_widget(profile)
        
        main_layout.add_widget(header)
        
        #Love radar
        radar_card = self.create_card(
            "LOVE RADAR\nDiscover users around you.",
            (0.30, 0.13, 0.38, 1),
            height = dp(160)
        )
        
        main_layout.add_widget(radar_card)
        
        #Love activity