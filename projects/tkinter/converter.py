import tkinter as tk


def button_action():
    if option.cget("text") == "mi to km":
        miles = float(entry.get())
        km = miles * 1.60934
        label_4.config(text=f"{km:.2f}")
        label_2.config(text="miles")
        label_5.config(text="km")
    elif option.cget("text") == "km to mi":
        label_2.config(text="km")
        label_5.config(text="miles")
        km = float(entry.get())
        miles = km / 1.60934
        label_4.config(text=f"{miles:.2f}")
    elif option.cget("text") == "kg to lbs":
        kg = float(entry.get())
        lbs = kg * 2.20462
        label_4.config(text=f"{lbs:.2f}")
        label_2.config(text="kg")
        label_5.config(text="lbs")
    elif option.cget("text") == "lbs to kg":
        label_2.config(text="lbs")
        label_5.config(text="kg")
        lbs = float(entry.get())
        kg = lbs / 2.20462
        label_4.config(text=f"{kg:.2f}")
    else:
        label_4.config(text="Select a conversion type")


# Window
window = tk.Tk()
window.title("Converter")
window.minsize(width=450, height=280)
window.config(padx=20, pady=20)

# Label
label = tk.Label(text="Convert to KM", font=("Arial", 16, "bold"))
#label.config(padx=10, pady=10)
label.grid(column=1 , row=0, pady=10, padx=5)

selection = ["mi to km", "km to mi", "kg to lbs", "lbs to kg"]
opt = tk.StringVar(window)
opt.set("Select conversion")
option = tk.OptionMenu(window, opt, *selection, command=lambda x: label.config(text=opt.get()))
option.grid(column=1, row=1)

# Entry
entry = tk.Entry(width=20)
entry.grid(column=1, row=2, pady=10, padx=5)
# Labels
label_2 = tk.Label(text="units", font=("Arial", 10))
label_2.grid(column=2, row=2, pady=10, padx=5)
label_3 = tk.Label(text="cenverted:", font=("Arial", 10))
label_3.grid(column=0, row=3, pady=10, padx=5)
label_4 = tk.Label(text="0", font=("Arial", 10))
label_4.grid(column=1, row=3, pady=10, padx=5)
label_5 = tk.Label(text="km", font=("Arial", 10))
label_5.grid(column=2, row=3, pady=10, padx=5)
# Button
button = tk.Button(text="Convert", command=button_action)
button.grid(column=1, row=4, pady=10, padx=5)


if __name__ == "__main__":
    window.mainloop()