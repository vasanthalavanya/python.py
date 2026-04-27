import tkinter as tk 

def click():
    print("hello cse3 students")

    window = tk.Tk()

    button = tk.Button(window, text="Click Me",command=click)

    button.pack()
    window.mainlopp()
