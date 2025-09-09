import os
import time
from bdb import Breakpoint
from tkinter import *
from tkinter import ttk
from tkinter.ttk import *
import keyboard
import time
import threading
from PIL import Image, ImageTk

IS_ON = True

app = Tk()
app.geometry("500x500")
app.title("Vanishing text")





image = Image.open("C:/Users/olcza/Desktop/vanishing_text/theme.jpg").resize((500,500))
canvas = Canvas(app, width=500, height=500)
canvas.place(x=0, y=0)
image = ImageTk.PhotoImage(image)
canvas.create_image( 0, 0, image = image, anchor="nw")
title_label = Label(app, text="Welcome to Genius vs. Vanish!", font=("Arial", 25))
title_label.place(x=20, y=100)

description_label = Label(app,text="Confront your creativity with time and never stop writing!\n"
                                   "Or else you will lose your whole work!\n"
                                   "Never lose thought, write all at one time or in 5 seconds you will have to start over!", justify=CENTER, font=("Arial", 8, "bold"))

description_label.place(x=20, y=180)
value = 0


def save(text):
    with open("text.txt", "w") as text_file:
        text_file.write(f"{text}")

def logic(event):
    global value, IS_ON
    frame = Frame(app, width=300, height=200, borderwidth=2, relief="ridge")
    frame.place(x=120, y=50)
    title_label.config(text="")
    description_label.config(text="")
    label = Label(frame,
                  text="Welcome to Genius vs. Vanish!\n Confront your creativity with time and never stop writing!\nOr else you will lose your whole work!\nNever lose thought, write all at one time or in 5 secends you will have to start over!",
                  wraplength=300, justify=LEFT)
    label.place(x=0, y=50)

    label.configure(text="")
    frame.configure(borderwidth=0)
    num = Label(frame, font=("Arial",40,"bold"))
    num.place(x=135, y=65)
    text_var = StringVar()
    start_button.destroy()
    stop.destroy()
    entry = Entry(app, textvariable=text_var)
    entry.place(x=195, y=300, width=150)

    reset_button = Button(app, text="Reset", command=thread)
    reset_button.place(x=150, y=400)

    save_button = Button(app, text="Save", command=lambda:save(text))
    save_button.place(x=320, y=400)

    warning_timer = Label(app, text="", font=("Arial", 15, "bold"))
    warning_timer.place(x=20, y=20)

    for n in range(5,0, -1):
        num.configure(text=n)
        time.sleep(1)
    num.destroy()
    frame.configure(borderwidth=2, relief="ridge")
    while True:

        print(value)
        name = keyboard.get_hotkey_name()
        text = text_var.get()
        label.configure(text=text)
        if name == "":
            value = timer(value)
            warning_timer.configure(text=value)
        else:
            value = 0
        if value == 5:
            label.configure(text="")
            break




def timer(value):
    time.sleep(1)
    value += 1
    return value


def stop():
    global IS_ON
    IS_ON = False


def thread():
    t1 = threading.Thread(target=lambda: logic(event=Event))
    t1.start()




stop = Button(app, text="Stop", command=stop)
stop.place(x=220, y=300)

start_button = Button(app, text="Start", command=thread)
start_button.place(x=220, y=280)

# app.bind("<space>", logic)


app.mainloop()