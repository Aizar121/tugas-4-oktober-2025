from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.image import Image
from kivy.uix.filechooser import FileChooserIconView
from kivy.core.image import Image as CoreImage
from kivy.graphics.texture import Texture
from PIL import Image as PILImage
from io import BytesIO
import os

class ImageConverterApp(App):
    def build(self):
        self.layout = BoxLayout(orientation='vertical', padding=10, spacing=10)

        self.file_chooser = FileChooserIconView(filters=['*.jpg'], size_hint=(1, 0.6))
        self.convert_button = Button(text='Resize & Convert to PNG', size_hint=(1, 0.2))
        self.convert_button.bind(on_press=self.convert_image)

        self.image_display = Image(size_hint=(1, 0.2))

        self.layout.add_widget(self.file_chooser)
        self.layout.add_widget(self.convert_button)
        self.layout.add_widget(self.image_display)

        return self.layout

    def convert_image(self, instance):
        selected = self.file_chooser.selection
        if not selected:
            return

        jpg_path = selected[0]
        pil_image = PILImage.open(jpg_path)

        # Resize image to 300x300
        resized_image = pil_image.resize((300, 300))

        # Convert to PNG and save to buffer
        buf = BytesIO()
        resized_image.save(buf, format='PNG')
        buf.seek(0)

        # Display in Kivy
        core_image = CoreImage(buf, ext='png')
        self.image_display.texture = core_image.texture

        # Optionally save to file
        output_path = os.path.splitext(jpg_path)[0] + '_converted.png'
        resized_image.save(output_path)
        print(f"Gambar berhasil disimpan sebagai: {output_path}")

if __name__ == '__main__':
    ImageConverterApp().run()
