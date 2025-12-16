import tkinter as tk
from sqliteHandler.sqliteHandler import sqliteHandler

data = [10, 20, 15, 30, 25]

def main():
    sqlite_handler = sqliteHandler('db/test.db', 'test')
    sqlite_handler.create('202511301011', 10)
    sqlite_handler.create('202511301011', 20)
    sqlite_handler.read()
    def exit_fullscreen(event=None):
        root.destroy()

    def draw_graph(event=None):
        canvas.delete("all")

        w = canvas.winfo_width()
        h = canvas.winfo_height()

        if w < 10 or h < 10:
            return

        n = len(data)
        x_step = w / (n - 1)

        max_val = max(data)
        min_val = min(data)
        margin = h * 0.1
        scale = (h - margin * 2) / (max_val - min_val)

        for i in range(n - 1):
            x1 = i * x_step
            y1 = h - (data[i] - min_val) * scale - margin
            x2 = (i + 1) * x_step
            y2 = h - (data[i+1] - min_val) * scale - margin

            canvas.create_line(x1, y1, x2, y2, fill="blue", width=3)

    root = tk.Tk()
    root.attributes('-fullscreen', True)
    root.bind("<Escape>", exit_fullscreen)
    root.configure(bg='black')

    canvas = tk.Canvas(root, bg="white")
    canvas.place(x=0, y=0, relwidth=1, relheight=1)   # ★ これが重要！！

    root.bind("<Configure>", draw_graph)
    root.after(100, draw_graph)

    root.mainloop()

main()