from kivy.app import App
from kivy.uix.button import Button


class MySimpleApp(App):
    def build(self):
        # Returning a Button widget as the root widget
        return Button(text="Hello from Pydroid 3 + Kivy!")


if __name__ == "__main__":
    MySimpleApp().run()