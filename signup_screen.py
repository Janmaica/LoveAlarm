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
        
        title = Label(
            text = "LOVE ALARM"
        )
        
        self.fullname_field = TextInput(
            text = "FULL NAME",
            hint_text = "Enter your full name"
        )
        
        self.username_field = TextInput (
            text = "USERNAME",
            hint_text = "Choose a username"
        )
        
        self.email_address_field = TextInput(
            text = "EMAIL ADDRESS",
            hint_text = "Enter your email"
        )
        
        self.password_field = TextInput(
            text = "PASSWORD",
            hint_text = "Create a password"
        )
        
        self.confirm_password_field = TextInput(
            text = "CONFIRM PASSWORD",
            hint_text = "Re-enter your password"
        )
        
        registration_layout.add_widget(self.fullname_field)
        registration_layout.add_widget(self.username_field)
        registration_layout.add_widget(self.email_address_field)
        registration_layout.add_widget(self.password_field)
        registration_layout.add_widget(self.confirm_password_field)
        
        create_account_button = Button(
            text = "CREATE ACCOUNT"
        )
        
        registration_layout.add_widget(create_account_button)
        
        footer = Label(
            text="Already have an account? [color=ff75ad]Log In[/color]",
            markup=True,
            font_size=sp(12),
            color=(0.83, 0.77, 0.89, 1),
            size_hint_y=None,
            height=dp(35)
        )
        
        registration_layout.add_widget(footer)
        
        self.add_widget(registration_layout)