from tkinter import *
from tkinter import colorchooser


class MiniPaint:
    def __init__(self, root):
        self.root = root
        self.root.title("Мини рисувалка")

        self.color = "black"
        self.size = 3

        Button(root, text="Цвят", command=self.choose_color).pack(side=LEFT)

        Button(root, text="Тънка", command=lambda: self.change_size(2)).pack(side=LEFT)
        Button(root, text="Средна", command=lambda: self.change_size(5)).pack(side=LEFT)
        Button(root, text="Дебела", command=lambda: self.change_size(10)).pack(side=LEFT)

        Button(root, text="Гумичка", command=self.eraser).pack(side=LEFT)

        Button(root, text="Изчисти всичко", command=self.clear_canvas).pack(side=LEFT)

        self.canvas = Canvas(root, bg="white", width=800, height=500)
        self.canvas.pack(fill=BOTH, expand=True)

        self.canvas.bind("<B1-Motion>", self.draw)

    def draw(self, event):
        x = event.x
        y = event.y

        self.canvas.create_oval(
            x,
            y,
            x + self.size,
            y + self.size,
            fill=self.color,
            outline=self.color
        )

    def choose_color(self):
        selected = colorchooser.askcolor()[1]
        if selected:
            self.color = selected

    def change_size(self, new_size):
        self.size = new_size

    def eraser(self):
        self.color = "white"

    def clear_canvas(self):
        self.canvas.delete("all")


root = Tk()
app = MiniPaint(root)
root.mainloop()
