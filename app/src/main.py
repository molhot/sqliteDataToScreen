import tkinter as tk

def run_gui():
    root = tk.Tk()
    root.title("Tkinter Docker App")
    label = tk.Label(root, text="Hello, Tkinter!")
    label.pack()
    root.mainloop()

if __name__ == "__main__":
    run_gui()
