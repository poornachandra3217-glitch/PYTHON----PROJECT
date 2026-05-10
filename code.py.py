# Name of the Project : 

# Members of team : D Ramya Sree
#                   M Poorna Chandra
import tkinter as tk
from tkinter import filedialog, messagebox
from tkinterdnd2 import DND_FILES, TkinterDnD
from PIL import Image, ImageTk

class ImageResizer:
    def __init__(self, root):
        self.root = root
        self.root.title("Image Resizer with Drag & Drop")
        self.root.geometry("650x550")

        self.image_path = None

        # Drag & Drop Area
        self.drop_label = tk.Label(root, text="Drag & Drop Image Here",
                                   bg="lightgray", width=40, height=5)
        self.drop_label.pack(pady=10)

        self.drop_label.drop_target_register(DND_FILES)
        self.drop_label.dnd_bind('<<Drop>>', self.drop_image)

        # OR select button
        tk.Button(root, text="Select Image", command=self.load_image).pack(pady=5)

        # Width
        tk.Label(root, text="Width").pack()
        self.width_entry = tk.Entry(root)
        self.width_entry.pack()

        # Height
        tk.Label(root, text="Height").pack()
        self.height_entry = tk.Entry(root)
        self.height_entry.pack()

        # Aspect Ratio
        self.keep_ratio = tk.BooleanVar()
        tk.Checkbutton(root, text="Maintain Aspect Ratio", variable=self.keep_ratio).pack()

        # Resize button
        tk.Button(root, text="Resize & Save", command=self.resize_image).pack(pady=10)

        # Image preview
        self.image_label = tk.Label(root)
        self.image_label.pack()

    def drop_image(self, event):
        file_path = event.data.strip('{}')  # remove curly braces
        self.load_image(file_path)

    def load_image(self, path=None):
        if not path:
            path = filedialog.askopenfilename(
                filetypes=[("Image files", "*.jpg *.png *.jpeg")]
            )

        if path:
            self.image_path = path
            img = Image.open(self.image_path)
            self.show_image(img)

    def show_image(self, img):
        img.thumbnail((300, 300))
        self.tk_img = ImageTk.PhotoImage(img)
        self.image_label.config(image=self.tk_img)

    def resize_image(self):
        if not self.image_path:
            messagebox.showerror("Error", "No image selected!")
            return

        try:
            width = int(self.width_entry.get())
            height = int(self.height_entry.get())

            img = Image.open(self.image_path)

            if self.keep_ratio.get():
                img.thumbnail((width, height))
            else:
                img = img.resize((width, height))

            save_path = filedialog.asksaveasfilename(defaultextension=".jpg")

            if save_path:
                img.save(save_path)
                messagebox.showinfo("Success", "Image saved successfully!")

        except Exception as e:
            messagebox.showerror("Error", str(e))


if __name__ == "__main__":
    root = TkinterDnD.Tk()
    app = ImageResizer(root)
    root.mainloop()