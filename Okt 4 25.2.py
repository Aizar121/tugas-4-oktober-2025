import matplotlib.pyplot as plt
import numpy as np
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.image import Image
from kivy.uix.button import Button
from kivy.core.image import Image as CoreImage
from io import BytesIO

class MultiGraphApp(App):
    def build(self):
        self.layout = BoxLayout(orientation='vertical', padding=10, spacing=10)

        # Tombol-tombol grafik
        self.bar_button = Button(text='Grafik Bar', size_hint=(1, 0.2))
        self.scatter_button = Button(text='Scatter Plot', size_hint=(1, 0.2))
        self.log_button = Button(text='Skala Logaritmik', size_hint=(1, 0.2))

        self.bar_button.bind(on_press=self.plot_bar)
        self.scatter_button.bind(on_press=self.plot_scatter)
        self.log_button.bind(on_press=self.plot_log)

        # Widget gambar
        self.image = Image()

        # Tambahkan ke layout
        self.layout.add_widget(self.bar_button)
        self.layout.add_widget(self.scatter_button)
        self.layout.add_widget(self.log_button)
        self.layout.add_widget(self.image)

        return self.layout

    def show_plot(self):
        buf = BytesIO()
        plt.savefig(buf, format='png')
        buf.seek(0)
        plt.close()

        core_image = CoreImage(buf, ext='png')
        self.image.texture = core_image.texture

    def plot_bar(self, instance):
        categories = ['A', 'B', 'C', 'D']
        values = [23, 45, 12, 37]

        plt.figure(figsize=(5, 3))
        plt.bar(categories, values, color='skyblue')
        plt.title('Grafik Bar')
        plt.tight_layout()
        self.show_plot()

    def plot_scatter(self, instance):
        x = np.random.rand(50)
        y = np.random.rand(50)

        plt.figure(figsize=(5, 3))
        plt.scatter(x, y, color='green')
        plt.title('Scatter Plot')
        plt.tight_layout()
        self.show_plot()

    def plot_log(self, instance):
        x = np.linspace(1, 100, 100)
        y = np.log(x)

        plt.figure(figsize=(5, 3))
        plt.plot(x, y, color='red')
        plt.title('Grafik Logaritmik')
        plt.xlabel('x')
        plt.ylabel('log(x)')
        plt.tight_layout()
        self.show_plot()

if __name__ == '__main__':
    MultiGraphApp().run()
