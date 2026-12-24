from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.core.window import Window
from kivy.uix.anchorlayout import AnchorLayout


Window.clearcolor = (0.13, 0.08, 0.17, 1)

class LoveAlarmApp(App):
    def build(self):
        layout = BoxLayout(orientation = "vertical", padding = 30, spacing = 15)
        
        app_title = Label(
            text = "LOVE ALARM", 
            font_size = 32, 
            bold = True, color = (1, 0.65, 0.82, 1), size_hint = (1, 0.3))
        
        tag_line = Label(
            text = "A little closer to your love story.", 
            color = (0.8, 0.7, 1, 1), 
            size_hint = (1, 0.2))
        
        welcome_message = Label(
            text = "Welcome!", 
            bold = True, color = (1, 1, 1, 1), 
            font_size = 35,
            size_hint = (1, 2.5))
        
        message = Label(
            text = "Discover who's around you",
            color = (0.8, 0.7, 1, 1), 
            size_hint = (1, 0.2)
        )
        
        login_button = Button(
            text = "LOGIN",
            background_color = (1, 0.2, 0.5, 1),
            color = (1, 1, 1, 1),font_size = 18, 
            background_normal = "", 
            bold = True, 
            size_hint = (0.8, 1),
            size_hint_y = None,
            pos_hint = {"center_x": 0.5,
                        "height": 50})
        
        signup_button  = Button(
            text = "CREATE AN ACCOUNT", 
            background_color = (0.29, 0.0, 0.51, 1), 
            color = (1, 1, 1, 1), 
            background_normal = "",
            size_hint = (0.8, 1),
            size_hint_y = None,
            pos_hint = {"center_x": 0.5,
                        "height": 50})
        
        footer = Label(
            text = "Love is closer than you think.",
            color = (0.8, 0.7, 1, 1), 
            size_hint = (1, 0.2)
        )
        
        layout.add_widget(app_title)
        layout.add_widget(tag_line)
        layout.add_widget(welcome_message)
        layout.add_widget(message)
        
        layout.add_widget(login_button)
        layout.add_widget(signup_button)
        
        layout.add_widget(footer)
        
        return layout
    
LoveAlarmApp().run()