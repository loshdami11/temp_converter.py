import tkinter as tk
from tkinter import messagebox

# Convert function
def convert_temperature():
    try:
        temp = float(entry_temp.get())
        if temp_type.get() == "Celsius to Fahrenheit":
            converted = (temp * 9/5) + 32
            result_label.config(text=f"{temp}°C = {converted:.2f}°F")
        else:
            converted = (temp - 32) * 5/9
            result_label.config(text=f"{temp}°F = {converted:.2f}°C")
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid number.")

# Main window
root = tk.Tk()
root.title("Temperature Converter")
root.geometry("350x250")

# title
tk.Label(root, text="Temperature Converter", font=("Arial", 14, "bold"), bg="#f4f4f4").pack(pady=10)

entry_temp = tk.Entry(root, font=("Arial", 12))
entry_temp.pack(pady=5)

temp_type = tk.StringVar(value="Celsius to Fahrenheit")
options = ["Celsius to Fahrenheit", "Fahrenheit to Celsius"]
tk.OptionMenu(root, temp_type, *options).pack(pady=5)

# Convert button
tk.Button(root, text="Convert", font=("Arial", 12), bg="#c9d2d7", fg="white",
          command=convert_temperature).pack(pady=10)

# Result label
result_label = tk.Label(root, text="", font=("Arial", 12), bg="#f4f4f4")
result_label.pack(pady=5)

#run the app
root.mainloop()
