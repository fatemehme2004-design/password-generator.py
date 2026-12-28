from tkinter import Tk, Label, Button, Entry
import random

window = Tk()
window.title("Password Generator")

site_label = Label(window, text="Site")
site_label.grid(row=0, column=0, pady=10, padx=10)

site_entry = Entry(window, width=30)
site_entry.grid(row=0, column=1, pady=10, padx=10)

username_label = Label(window, text="Username")
username_label.grid(row=1, column=0, pady=10, padx=10)

username_entry = Entry(window, width=30)
username_entry.grid(row=1, column=1, pady=10, padx=10)

password_label = Label(window, text="Password")
password_label.grid(row=2, column=0, pady=10, padx=10)

password_entry = Entry(window, width=15)
password_entry.grid(row=2, column=1, pady=10, padx=10)

password_entry.config(state="readonly")

def generate_button_clicked():
    characters = "abcdefghijklmnpqrstuvwxyz123456789"
    password = ""

    for i in range(10):
        password = password + random.choice(characters)

    password_entry.config(state="normal")
    password_entry.delete(0, "end")
    password_entry.insert(0, password)
    password_entry.config(state="readonly")


generate_button = Button(window, text="Generate", command=generate_button_clicked)
generate_button.grid(row=3, column=1, pady=10, padx=10)

window.mainloop()