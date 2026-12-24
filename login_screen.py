from kivy.uix.boxlayout import BoxLayout
from kivy.core.window import Window
from kivy.uix.label import Label

Window.clearcolor = (0.13, 0.08, 0.17, 1)

class LoginScreen(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        label = Label(text = "Login")
app = LoginScreen()
        