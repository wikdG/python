import tkinter as tk
from tkinter import messagebox
from random import choice, randint, shuffle
import pyperclip
import json


def create_password():
    password_entry.delete(0, tk.END)
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u',
               'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P',
               'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    password_letters = [choice(letters) for _ in range(randint(10, 12))]
    password_symbols = [choice(symbols) for _ in range(randint(3, 4))]
    password_numbers = [choice(numbers) for _ in range(randint(2, 4))]
    password_list = password_letters + password_symbols + password_numbers
    shuffle(password_list)

    password = "".join(password_list)
    password_entry.insert(0, password)
    pyperclip.copy(password)
    return password


def show_password():
    password_entry.config(
        show="" if password_entry.cget('show') == "*" else "*"
    )


# TODO
# passwords must be encrypted
# ideally using a master password
def save_password():
    login = login_entry.get().lower()
    username = user_entry.get()
    password = password_entry.get()
    user_pass = {
        login: {
            'username': username,
            'password': password,
        }
    }

    if len(login) == 0 or len(password) == 0:
        messagebox.showinfo(title="Empty", message="Make sure you haven't left any fields empty.")
    elif len(password) < 15:
        messagebox.showinfo(title="Unsecure", message="Make sure you have at least 15 characters.")
    else:
        try:
            with open("data.json", "r") as file:
                data = json.load(file)
        except FileNotFoundError:
            with open("data.json", "w") as file:
                json.dump(user_pass, file, indent=4)
        else:
            data.update(user_pass)
            with open("data.json", "w") as file:
                json.dump(data, file, indent=4)
        finally:
            login_entry.delete(0, tk.END)
            user_entry.delete(0, tk.END)
            password_entry.delete(0, tk.END)
            #opt.set("Source")


# TODO: upper-casing, lower-casing search
def find_login():
    login_tofind = login_entry.get()
    try:
        with open("data.json") as file:
            data = json.load(file)

    except FileNotFoundError:
        messagebox.showinfo(title="Error", message="No such file")
    else:
        if login_tofind in data:
            login = login_tofind
            username = data[login_tofind]['username']
            password = data[login_tofind]['password']
            messagebox.showinfo(title='Login', message=f"Login details for {login}\nUsername: {username} \n"
                                                       f"Password: {password}")
        else:
            messagebox.showinfo(title="Error", message=f"No details for {login_tofind}")
        print(data)


eigengrau = "#16171D"
white = "#F2F0E7"

window = tk.Tk()
window.title("Password Manager")
window.config(relief="ridge", bg=eigengrau, bd=5, padx=20, pady=10)
tk_bg=window["bg"]

canvas = tk.Canvas(window, background=tk_bg, highlightbackground=tk_bg,width=300, height=35)
canvas.create_text(150, 10, text='A wonderful login', anchor='n', font='bold', fill=white)
canvas.grid(row=0, column=1, columnspan=3, padx=3, pady=3)


# TODO: Make selection for what type of credentials.
# Source selection
#selection = tk.Label()
#source = ['website', 'app', 'e-mail']
#opt = tk.StringVar(window)
#opt.set("Source")
#option = tk.OptionMenu(window, opt, *source, command=lambda x: selection.config(text=opt.get()))
#option.grid(row=1, column=0)

login_label = tk.Label(window, text="Login:", bg=eigengrau, foreground=white)
login_label.grid(row=2, column=0, padx=3, pady=3)

login_entry = tk.Entry(window)
login_entry.focus()
login_entry.grid(row=2, column=1, columnspan=2, sticky="ew")

search_button = tk.Button(window, text="Search", command=find_login)
search_button.grid(row=2, column=3, padx=3, sticky="ew")

user_label = tk.Label(window, text="Username:", bg=eigengrau, foreground=white)
user_label.grid(row=3, column=0, padx=3, pady=3)

user_entry = tk.Entry(window)
user_entry.grid(row=3, column=1, columnspan=3, sticky="ew")

password_label = tk.Label(window, text="Password:", bg=eigengrau, foreground=white)
password_label.grid(row=4, column=0, padx=3, pady=3)

# Toggle button, to hide/show password. command=show_password()
show_password_button = tk.Button(window, text="show",command=show_password)
show_password_button.grid(row=4, column=1, sticky="ew")

password_entry = tk.Entry(window, show="*")
password_entry.grid(row=4, column=2, padx=3, pady=3, sticky='ew')

# Toggle button to create password, command=create_password()
button = tk.Button(window, text="Generate", command=create_password)
button.grid(row=4, column=3, padx=3, sticky="ew")

button_add = tk.Button(window, text="Save password", command=save_password)
button_add.grid(row=5, column=1, columnspan=2, padx=3, pady=3, sticky="ew")


if "__main__" == __name__:
    window.mainloop()

