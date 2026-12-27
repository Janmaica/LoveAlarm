from kivy.uix.floatlayout import FloatLayout
from kivy.uix.image import Image
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.label import Label
from kivy.uix.button import Button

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
        
        #welcome text
        
        welcome = Label(
            text = "Welcome, Mi Amor..."
        )
        
        login_layout.add_widget(welcome)
        
        self.username_field = TextInput(
            hint_text = "Username"
            
        )
        self.password_field = TextInput(
            hint_text = "Password",
            password = True
        )
        
        self.message_label = Label(
            text = "",
            color = (1, 0.4, 0.6, 1),
            size_hint_y = None,
            height = 35
        )
        
        login_layout.add_widget(self.username_field)
        login_layout.add_widget(self.password_field)
        login_layout.add_widget(self.message_label)
        
        login_button = Button(
            text = "Log In"
        )
        
        login_button.bind(on_release = self.login)
        
        login_layout.add_widget(login_button)
        
        self.add_widget(login_layout)
        
    def validate_login(self, username, password):
        if username == "" and password == "":
            return "Both fields are required."
        elif username == "":
            return "Username is required."
        elif password == "":
            return "Password is required."
        else:
            return "Ready for authentication"
    
    def login(self, instance):
        username = self.username_field.text
        password = self.password_field.text
        
        result = self.validate_login(username, password)
        self.message_label.text = result
        print(result)