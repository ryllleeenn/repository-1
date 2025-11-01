from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.core.window import Window
from kivy.graphics import Rectangle, Color
from math import *
import kivy.utils


class CalculatorLayout(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'vertical'

        # Set phone-like window size for desktop testing (adjustable)
        Window.size = (360, 600)

        # Load and draw background image
        with self.canvas.before:
            self.bg_rect = Rectangle(source='spiderman_bg.jpg', pos=self.pos, size=Window.size)
        self.bind(size=self.update_bg, pos=self.update_bg)

        # Entry widget for input and output
        self.entry = TextInput(
            font_size=32, size_hint=(1, .2),
            multiline=False, halign='right', background_color=(0, 0, 0, 0.5),
            foreground_color=(1, 1, 1, 1), readonly=False
        )
        self.add_widget(self.entry)

        # Buttons layout
        self.buttons_grid = GridLayout(cols=4, spacing=5, size_hint=(1, 0.6))
        buttons = [
            ['7', '8', '9', '/'],
            ['4', '5', '6', '*'],
            ['1', '2', '3', '-'],
            ['.', '0', 'C', '+'],
            ['sin', 'cos', 'tan', '='],
            ['√', 'log', 'xʸ', 'Theme']
        ]
        for row in buttons:
            for label in row:
                btn = Button(
                    text=label,
                    font_size=24,
                    background_color=[0, 0, 0, 0.5],
                    color=[1, 1, 1, 1],
                    bold=True,
                    background_normal='',  # Disable default background to show color
                )
                btn.bind(on_press=self.on_button_press)
                self.buttons_grid.add_widget(btn)
        self.add_widget(self.buttons_grid)

        # Track dark mode theme
        self.dark_mode = True
        self.apply_theme()

    def update_bg(self, *args):
        self.bg_rect.size = self.size
        self.bg_rect.pos = self.pos

    def on_button_press(self, instance):
        text = instance.text

        if text == 'C':
            self.entry.text = ''
        elif text == '=':
            self.calculate()
        elif text == 'sin':
            self.apply_math_func(sin)
        elif text == 'cos':
            self.apply_math_func(cos)
        elif text == 'tan':
            self.apply_math_func(tan)
        elif text == '√':
            self.apply_math_func(sqrt)
        elif text == 'log':
            self.apply_math_func(log10)
        elif text == 'xʸ':
            self.entry.text += '**'
        elif text == 'Theme':
            self.toggle_theme()
        else:
            self.entry.text += text

    def apply_math_func(self, func):
        try:
            val = float(self.entry.text)
            if func in {sin, cos, tan}:
                val = radians(val)
            result = func(val)
            self.entry.text = str(result)
        except Exception:
            self.entry.text = 'Error'

    def calculate(self):
        try:
            # Safely evaluate the expression with limited functions
            allowed_names = {
                k: v for k, v in vars(math).items() if not k.startswith("__")
            }
            allowed_names['pow'] = pow  # add pow explicitly if needed
            result = eval(self.entry.text, {"__builtins__": None}, allowed_names)
            self.entry.text = str(result)
        except Exception:
            self.entry.text = 'Error'

    def toggle_theme(self):
        self.dark_mode = not self.dark_mode
        self.apply_theme()

    def apply_theme(self):
        if self.dark_mode:
            Window.clearcolor = (0.1, 0.1, 0.1, 1)
            self.entry.background_color = (0, 0, 0, 0.5)
            self.entry.foreground_color = (1, 1, 1, 1)
            for btn in self.buttons_grid.children:
                btn.background_color = (0, 0, 0, 0.5)
                btn.color = (1, 1, 1, 1)
        else:
            Window.clearcolor = (1, 1, 1, 1)
            self.entry.background_color = (1, 1, 1, 0.5)
            self.entry.foreground_color = (0, 0, 0, 1)
            for btn in self.buttons_grid.children:
                btn.background_color = (1, 1, 1, 0.5)
                btn.color = (0, 0, 0, 1)


class CalculatorApp(App):
    def build(self):
        return CalculatorLayout()


if __name__ == '__main__':
    CalculatorApp().run()
