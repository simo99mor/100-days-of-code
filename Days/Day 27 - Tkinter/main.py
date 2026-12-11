import tkinter

window = tkinter.Tk()
window.title("My first GUI program")
window.minsize(width=300, height=300)

# Label
my_label = tkinter.Label(text="I am a Label", font=("Arial", 24, "italic"))
my_label.pack(side="left")


# keeps the window on screen
window.mainloop()
