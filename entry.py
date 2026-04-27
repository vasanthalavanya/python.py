import tkinter as tk
def show():
    print(entry.get())
window = tk.TK()
entry = tk.Entry(window)
entry.pick()
button = tk.Button(window, text="Submit",command=show)
button.pack()
window.mainloop()