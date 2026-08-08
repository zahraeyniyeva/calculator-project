import tkinter as tk
window = tk.Tk()
window.title("Calculator")
window.geometry("500x500")
window.configure(bg="#670856")

icon=tk.PhotoImage(file=r"C:\Users\Asus\Desktop\calculatorproject\iconcalculator.png")
window.iconphoto(True, icon)
display = tk.Entry(
    window,
    font = ("Times New Roman", 23),
    bg = "#934eac",
    fg = "white",
    justify = "right",
    bd = 1
    )
display.pack(padx=20,pady=20,fill="x")
frame = tk.Frame(window, bg = "#670856")
frame.pack()
def click(number):
    display.insert(tk.END,number)
numbers = ["7", "8", "9",
           "4", "5", "6",
           "1", "2", "3",
           "0"]
operators = [
    ("+", "+"),
    ("-", "-"),
    ("×", "*"),
    ("÷", "/")
    ]
for i, number in enumerate(numbers):
    button = tk.Button(
        frame,
        text = number,
        font = ("Times New Roman", 17),
        bg = "#85e4b9",
        fg = "dark violet",
        width = 5,
        height = 2,
        command = lambda n = number: click(n)
    )
    button.grid(
        row = i//3,
        column = i%3,
        padx = 5,
        pady = 5
    )
button0 = tk.Button(
    frame,
    text = "0",
    font = ("Times New Roman", 17),
    bg = "#85e4b9",
    fg = "dark violet",
    height = 2,
    width = 5,
    command = lambda: click("0")
)
button0.grid(row = 3, column = 1, padx = 5, pady = 5)
for i, (text, operations) in enumerate(operators):
    button = tk.Button(
        frame,
        text = text,
        font = ("Times New Roman", 17),
        bg = "#85e4b9",
        fg = "dark violet",
        height = 2,
        width = 5,
        command = lambda op = operations: click(op)
    )
    button.grid(row = i, column = 3, padx = 5, pady = 5)
def calculate():
    try:
        expression=display.get()
        res = eval(expression)
        display.delete(0, tk.END)
        display.insert(0, res)
    except Exception:
        display.delete(0,tk.END)
        display.insert(0,"Мяв ^-^")
equal = tk.Button(
    frame,
    text = "=",
    font = ("Times New Roman", 17),
    bg = "#85e4b9",
    fg = "dark violet",
    width = 5,
    height = 2,
    command=calculate
)  
equal.grid(row=3,column=2, padx=5,pady=5)
def clear():
    display.delete(0,tk.END)
ac=tk.Button(
    frame,
        text = "AC",
        font = ("Times New Roman", 17),
        bg = "#85e4b9",
        fg = "dark violet",
        width = 5,
        height = 2,
        command=clear
)
ac.grid(row=3, column=0, padx=5,pady=5)
point=tk.Button(
    frame,
    text = ".",
    font = ("Times New Roman", 17),
    bg = "#85e4b9",
    fg = "dark violet",
    width = 5,
    height = 2,
    command=lambda: click(".")
)
def backspace():
    ans = display.get()
    display.delete(0,tk.END)
    display.insert(0,ans[:-1])
back=tk.Button(
    frame,
    text = "⌫",
    font = ("Times New Roman", 17),
    bg = "#85e4b9",
    fg = "dark violet",
    width = 5,
    height = 2,
    command=backspace
)
back.grid(row=4,column=1,padx=5,pady=5)
point.grid(row=4,column=0,padx=5,pady=5)
window.mainloop()