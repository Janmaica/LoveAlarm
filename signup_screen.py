from kivy.uix.floatlayout import FloatLayout
from kivy.uix.image import Image
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.metrics import dp,sp
from kivy.graphics import Color, RoundedRectangle

class SignupScreen(FloatLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        
        background = Image(
            source = "assets/login_screen_bg.png",
            allow_stretch = True,
            keep_ratio = False,
            size_hint = (1, 1),
            pos_hint = {"x": 0, "y": 0}
        )
        
        self.add_widget(background)
        
        registration_layout = BoxLayout(
            orientation = "vertical",
            padding = [dp(28), dp(30)],
            spacing = dp(12),
            size_hint = (0.88, 0.85),
            pos_hint = {"center_x": 0.5, "center_y": 0.47}
        )
        
        self.add_widget(registration_layout)