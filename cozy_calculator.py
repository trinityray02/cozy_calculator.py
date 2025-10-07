import tkinter as tk
import math

# Window config
root = tk.Tk()
root.title("Cozy Calculator")
root.geometry("450x680")
root.config(bg="#FBEAFF")
root.resizable(False, False)

# Color and font settings
BG_COLOR = "#FBEAFF"
BTN_BG = "#FF99CC"
BTN_HOVER = "#FFCCE5"
ENTRY_BG = "#FFF0F5"
BTN_FONT = ("Helvetica", 16, "bold")
ENTRY_FONT = ("Helvetica", 24)

# Expression handler
def on_click(event):
    btn_text = event.widget["text"]
    if btn_text == "=":
        try:
            expression = display_var.get().replace('^', '**').replace('π', str(math.pi))
            result = str(eval(expression))
            display_var.set(result)
        except:
            display_var.set("Error")
    elif btn_text == "C":
        display_var.set("")
    elif btn_text == "√":
        try:
            result = math.sqrt(float(display_var.get()))
            display_var.set(str(result))
        except:
            display_var.set("Error")
    elif btn_text == "log":
        try:
            result = math.log10(float(display_var.get()))
            display_var.set(str(result))
        except:
            display_var.set("Error")
    elif btn_text == "sin":
        try:
            result = math.sin(math.radians(float(display_var.get())))
            display_var.set(str(result))
        except:
            display_var.set("Error")
    elif btn_text == "cos":
        try:
            result = math.cos(math.radians(float(display_var.get())))
            display_var.set(str(result))
        except:
            display_var.set("Error")
    elif btn_text == "tan":
        try:
            result = math.tan(math.radians(float(display_var.get())))
            display_var.set(str(result))
        except:
            display_var.set("Error")
    else:
        display_var.set(display_var.get() + btn_text)

def on_enter(event):
    event.widget["bg"] = BTN_HOVER

def on_leave(event):
    event.widget["bg"] = BTN_BG

# Display
display_var = tk.StringVar()
display = tk.Entry(root, textvariable=display_var, font=ENTRY_FONT,
                   bg=ENTRY_BG, fg="black", bd=10, relief="sunken", justify="right")
display.pack(padx=10, pady=20, ipadx=8, ipady=12, fill="x")

# Button layout
buttons = [
    ["7", "8", "9", "/", "C"],
    ["4", "5", "6", "*", "π"],
    ["1", "2", "3", "-", "^"],
    ["0", ".", "=", "+", "√"],
    ["sin", "cos", "tan", "log"]
]

# Create buttons
for row_values in buttons:
    frame = tk.Frame(root, bg=BG_COLOR)
    frame.pack(pady=5)
    for val in row_values:
        btn = tk.Button(frame, text=val, bg=BTN_BG, fg="black", width=6, height=2,
                        font=BTN_FONT, relief="raised", bd=3, activebackground=BTN_HOVER)
        btn.pack(side="left", padx=6, pady=4)
        btn.bind("<Button-1>", on_click)
        btn.bind("<Enter>", on_enter)
        btn.bind("<Leave>", on_leave)

# Custom title label (as header inside app window)
title_label = tk.Label(root, text="🎀 Cozy Calculator", font=("Helvetica", 20, "bold"),
                       bg=BG_COLOR, fg="#CC0066")
title_label.place(x=120, y=0)

root.mainloop()