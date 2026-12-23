from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button

class LoveAlarmApp(App):
    def build(self):
        layout = BoxLayout(orientation = "vertical")
        
        app_title = Label(text = "LOVE ALARM")
        tag_line = Label(text = "A little closer to your love story.")
        welcome_message = Label(text = "Welcome!")
        message = Label(text = "Discover who's around you.")
        
        login_button = Button(text = "LOGIN",background_color = (1, 0.2, 0.5, 1),color = (1, 1, 1, 1),font_size = 20)
        signup_button  = Button(text = "CREATE AN ACCOUNT")
        
        footer = Label(text = "Love is closer than you think.")
        
        layout.add_widget(app_title)
        layout.add_widget(tag_line)
        layout.add_widget(welcome_message)
        layout.add_widget(message)
        
        layout.add_widget(login_button)
        layout.add_widget(signup_button)
        
        layout.add_widget(footer)
        
        return layout
    
LoveAlarmApp().run()