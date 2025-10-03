from kivy.app import App
from kivy.uix.button import Button
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.label import Label
import random

quotes = [
    "To Be Or Not To Be", 
    "The Course Of True Love Never Did Run Smooth", 
    "Hello I Am Mr Right",
    "All that glitters is not gold",
    "The better part of Valour, is Discretion"
]

class MyApp(App):
    def build(self):
        # Mobile-friendly layout
        self.label = Label(
            text=random.choice(quotes),
            size_hint=(0.8, 0.3),
            pos_hint={'center_x': 0.5, 'top': 0.8},
            color=(0, 1, 1, 1),
            font_size='20sp',
            text_size=(None, None),
            halign='center',
            valign='middle'
        )
        
        self.btn = Button(
            text="New Quote",
            size_hint=(0.6, 0.15),
            pos_hint={'center_x': 0.5, 'y': 0.1},
            color=(0, 0, 1, 1),
            background_color=(1, 1, 0, 1),
            font_size='18sp'
        )
        
        self.btn.bind(on_press=self.new_quote)
        
        root = FloatLayout()
        root.add_widget(self.label)
        root.add_widget(self.btn)
        return root
    
    def new_quote(self, instance):
        self.label.text = random.choice(quotes)

if __name__ == '__main__':
    MyApp().run()
