import random
import tkinter as tk

from PIL import Image, ImageTk


class CaptchaWidget(tk.Frame):
    def __init__(self, master, image_path, size=300, **kwargs):
        super().__init__(master, **kwargs)
        self.size = size
        self.tile_size = size // 3
        self.image = Image.open(image_path).resize((size, size))
        self.tiles = list(range(9))
        self.buttons = []
        self.selected_index = None
        self._create_buttons()
        self.reset()

    def _create_buttons(self):
        for i in range(9):
            btn = tk.Button(self, width=self.tile_size, height=self.tile_size, command=lambda idx=i: self.select_tile(idx))
            btn.grid(row=i // 3, column=i % 3)
            self.buttons.append(btn)

    def _update_tiles(self):
        for i, tile_index in enumerate(self.tiles):
            x = (tile_index % 3) * self.tile_size
            y = (tile_index // 3) * self.tile_size
            crop = self.image.crop((x, y, x + self.tile_size, y + self.tile_size))
            photo = ImageTk.PhotoImage(crop)
            self.buttons[i].config(image=photo)
            self.buttons[i].image = photo

    def reset(self):
        self.selected_index = None
        self.tiles = list(range(9))
        while self.tiles == list(range(9)):
            random.shuffle(self.tiles)
        self._update_tiles()

    def select_tile(self, index):
        if self.selected_index is None:
            self.selected_index = index
        else:
            i, j = self.selected_index, index
            self.tiles[i], self.tiles[j] = self.tiles[j], self.tiles[i]
            self.selected_index = None
            self._update_tiles()

    def is_solved(self):
        return self.tiles == list(range(9))