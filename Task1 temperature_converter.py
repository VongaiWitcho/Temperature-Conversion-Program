import tkinter as tk
from tkinter import messagebox

def convert():
    try:
        value = float(entry_temp.get())
        unit = unit_var.get()

        if unit == "Celsius":
            c = value
            f = (c * 9/5) + 32
            k = c + 273.15
        elif unit == "Fahrenheit":
            f = value
            c = (f - 32) * 5/9
            k = c + 273.15
        else:
            k = value
            c = k - 273.15
            f = (c * 9/5) + 32

        result.set(f"Celsius: {c:.2f} °C\nFahrenheit: {f:.2f} °F\nKelvin: {k:.2f} K")
    except ValueError:
        messagebox.showerror("Error", "Enter a valid number")

app = tk.Tk()
app.title("Temperature Converter")

tk.Label(app, text="Temperature Value").pack()
entry_temp = tk.Entry(app)
entry_temp.pack()

unit_var = tk.StringVar(value="Celsius")
tk.OptionMenu(app, unit_var, "Celsius", "Fahrenheit", "Kelvin").pack()

tk.Button(app, text="Convert", command=convert).pack(pady=5)

result = tk.StringVar()
tk.Label(app, textvariable=result).pack()

app.mainloop()
