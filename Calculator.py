import tkinter as tk

window = tk.Tk()
window.title("My app")
window.geometry("800x400")

window.grid_columnconfigure(0, weight=1)
window.grid_columnconfigure(1, weight=1)
window.grid_columnconfigure(2,weight=1)
window.grid_columnconfigure(3, weight=1)
window.grid_columnconfigure(4, weight=1)

head = tk.Label(window, text="Calculator", font=("Arial", 24))
head.grid(row=0, column=0, columnspan=3, sticky="nsew")

label = tk.Label(window, text="Enter Number: ", font=("Arial", 16))
label.grid(row=1,column=0, padx=5, pady=5, sticky="nsew")

entry = tk.Entry(window, font=("Arial", 16))
entry.grid(row=1, column=1, padx=1, pady=1, sticky="nsew")
def one():
    entry.insert(tk.END, "1")
b1 = tk.Button(window, text="1", font=("Arial", 16), command=one)
b1.grid(row=2, column=0, padx=1, pady=1, sticky="nsew")
def two():
    entry.insert(tk.END, "2")
b2 = tk.Button(window, text="2", font=("Arial", 16), command=two)
b2.grid(row=2, column=1, padx=1, pady=1, sticky="nsew")
def three():
    entry.insert(tk.END, "3")
b3 = tk.Button(window, text="3", font=("Arial", 16), command=three)
b3.grid(row=2, column=2, padx=1, pady=1, sticky="nsew")
def four():
    entry.insert(tk.END, "4")
b4 = tk.Button(window, text="4", font=("Arial", 16),command=four)
b4.grid(row=3, column=0, padx=1, pady=1, sticky="nsew")
def five():
    entry.insert(tk.END, "5")
b5 = tk.Button(window, text="5", font=("Arial", 16), command=five)
b5.grid(row=3, column=1, padx=1, pady=1, sticky="nsew")
def six():
    entry.insert(tk.END, "6")
b6 = tk.Button(window, text="6", font=("Arial", 16), command=six)
b6.grid(row=3, column=2, padx=1, pady=1, sticky="nsew")
def seven():
    entry.insert(tk.END, "7")
b7 = tk.Button(window, text="7", font=("Arial", 16), command=seven)
b7.grid(row=4, column=0, padx=1, pady=1, sticky="nsew")
def eight():
    entry.insert(tk.END, "8")
b8 = tk.Button(window, text="8", font=("Arial", 16), command=eight)
b8.grid(row=4, column=1, padx=1, pady=1, sticky="nsew")
def nine():
    entry.insert(tk.END, "9")
b9 = tk.Button(window, text="9", font=("Arial", 16), command=nine)
b9.grid(row=4, column=2, padx=1, pady=1, sticky="nsew")

def zero():
    entry.insert(tk.END, "0")
b10 = tk.Button(window, text="0", font=("Arial", 16), command=zero)
b10.grid(row=5, column=1, padx=1, pady=1, sticky="nsew")

def plus():
    entry.insert(tk.END, "+")
plus = tk.Button(window, text="+", command=plus)
plus.grid(row=2,column=3,padx=1, pady=1, sticky='nsew')
def minus():
    entry.insert(tk.END, "-")
minus = tk.Button(window, text="-", command=minus)
minus.grid(row=2,column=4,padx=1, pady=1, sticky='nsew')
def multiply():
    entry.insert(tk.END,"*")
multiply = tk.Button(window, text="*", command=multiply)
multiply.grid(row=3,column=3,padx=1, pady=1, sticky='nsew')
def divide():
    entry.insert(tk.END, "/")
divide = tk.Button(window, text="/", command=divide)
divide.grid(row=3,column=4,padx=1, pady=1, sticky='nsew')
def equal():
    try:
        expression = entry.get()
        result = eval(expression)
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert("0", tk.END)
equal = tk.Button(window, text="=", command=equal)
equal.grid(row=4,column=3,padx=1, pady=1, sticky='nsew')

clear = tk.Button(window, text="C", command=lambda: entry.delete(0, tk.END))
clear.grid(row=4,column=4,padx=1, pady=1, sticky='nsew')

window.mainloop()