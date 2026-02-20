import tkinter as tk
import re

def calculate():
    try:
        expr = entry.get()

        # Replace calculator symbols with Python operators
        expr = expr.replace("×", "*")
        expr = expr.replace("÷", "/")
        expr = expr.replace("−", "-")

        # Handle percentage logic like Windows Calculator
        expr = re.sub(r'(\d+(\.\d+)?)%', r'(\1/100)', expr)
        expr = re.sub(r'(\d+(\.\d+)?)\s*\+\s*(\d+(\.\d+)?)%', r'(\1 + (\1*\3/100))', expr)
        expr = re.sub(r'(\d+(\.\d+)?)\s*-\s*(\d+(\.\d+)?)%', r'(\1 - (\1*\3/100))', expr)

        result = eval(expr) if expr.strip() else 0
        history_box.insert(tk.END, f"{entry.get() if entry.get() else '0'} = {result}")
        entry.delete(0, tk.END)
        entry.insert(tk.END, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

def click(event):
    text = event.widget["text"]
    if text == "=":
        calculate()
    elif text == "C":
        entry.delete(0, tk.END)
        entry.insert(0, "0")
    elif text == "CE" or text == "⌫":
        entry.delete(len(entry.get())-1, tk.END)
        if not entry.get():
            entry.insert(0, "0")
    elif text == "+/-":
        try:
            current = float(entry.get())
            entry.delete(0, tk.END)
            entry.insert(tk.END, -current)
        except:
            pass
    elif text == "x²":
        try:
            current = float(entry.get())
            result = current**2
            history_box.insert(tk.END, f"{current}² = {result}")
            entry.delete(0, tk.END)
            entry.insert(tk.END, result)
        except:
            pass
    elif text == "1/x":
        try:
            current = float(entry.get())
            result = 1/current
            history_box.insert(tk.END, f"1/{current} = {result}")
            entry.delete(0, tk.END)
            entry.insert(tk.END, result)
        except:
            entry.delete(0, tk.END)
            entry.insert(tk.END, "Error")
    elif text == "√x":
        try:
            current = float(entry.get())
            result = current**0.5
            history_box.insert(tk.END, f"√{current} = {result}")
            entry.delete(0, tk.END)
            entry.insert(tk.END, result)
        except:
            entry.delete(0, tk.END)
            entry.insert(tk.END, "Error")
    else:
        if entry.get() == "0":
            entry.delete(0, tk.END)
        entry.insert(tk.END, text)

def key_input(event):
    if event.keysym == "Return":
        calculate()
    elif event.keysym == "BackSpace":
        entry.delete(len(entry.get())-1, tk.END)
        if not entry.get():
            entry.insert(0, "0")
    elif event.keysym == "Delete":
        entry.delete(0, tk.END)
        entry.insert(0, "0")
    elif event.char in "0123456789+-*/.%":
        if entry.get() == "0":
            entry.delete(0, tk.END)
        entry.insert(tk.END, event.char)

def toggle_history():
    if history_box.winfo_viewable():
        history_box.grid_remove()
    else:
        history_box.grid(row=0, column=4, rowspan=7, padx=10, pady=10, sticky="nsew")

def clear_history():
    history_box.delete(0, tk.END)

root = tk.Tk()
root.title("Calculator")
root.bind("<Key>", key_input)

# Responsive grid
for i in range(8):
    root.rowconfigure(i, weight=1)
for j in range(5):
    root.columnconfigure(j, weight=1)

# Display (default 0)
entry = tk.Entry(root, font=("Segoe UI", 20), bd=0, relief=tk.FLAT, justify=tk.RIGHT, bg="white", fg="black")
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10, sticky="nsew")
entry.insert(0, "0")

# History box (hidden by default)
history_box = tk.Listbox(root, font=("Segoe UI", 12), bg="#f0f0f0", fg="black", bd=0)
history_box.grid(row=0, column=4, rowspan=7, padx=10, pady=10, sticky="nsew")
history_box.grid_remove()

# Buttons layout
buttons = [
    ["%", "CE", "C", "⌫"],
    ["1/x", "x²", "√x", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "−"],
    ["1", "2", "3", "+"],
    ["+/-", "0", ".", "="]
]

buttons_list = []
for i, row in enumerate(buttons):
    for j, text in enumerate(row):
        if text == "=":
            btn = tk.Button(root, text=text, font=("Segoe UI", 16),
                            bg="#0078D7", fg="white", relief=tk.FLAT)  # Blue = button
        else:
            btn = tk.Button(root, text=text, font=("Segoe UI", 16),
                            bg="#f9f9f9", fg="black", relief=tk.FLAT)
        btn.grid(row=i+1, column=j, padx=2, pady=2, sticky="nsew")
        btn.bind("<Button-1>", click)
        buttons_list.append(btn)

# History toggle and clear buttons
history_btn = tk.Button(root, text="🕘 History", font=("Segoe UI", 14), command=toggle_history, relief=tk.FLAT, bg="#f9f9f9")
history_btn.grid(row=7, column=0, columnspan=2, pady=10, sticky="nsew")

clear_history_btn = tk.Button(root, text="Clear History", font=("Segoe UI", 12), command=clear_history, relief=tk.FLAT, bg="#f9f9f9")
clear_history_btn.grid(row=7, column=2, columnspan=2, pady=10, sticky="nsew")

root.mainloop()