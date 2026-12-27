from kivy.uix.floatlayout import FloatLayout
from kivy.uix.image import Image
from kivy.uix.boxlayout import BoxLayout

class LoginScreen(FloatLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        #my background image
        background = Image(
            source = "assets/login_screen_bg.png",
            allow_stretch = True,
            keep_ratio = False,
            size_hint = (1, 1),
            pos_hint = {"x": 0, "y": 0}
        )
        
        self.add_widget(background)
        
        #Login content
        login_layout = BoxLayout(
            orientation = "vertical",
            padding = 30,
            spacing = 15,
            size_hint = (0.9, 0.95),
            pos_hint = {"center_x":0.5, "center_y": 0.5}
        )
        
        self.add_widget(login_layout)