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