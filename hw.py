from tkinter import*
from tkinter import messagebox

def calculate_product():
    try:
        num1 = float(entry_box.get())
        num2 = float(entry_box2.get())
        product = num1 * num2
        result_label.config(text=f"Product: {product}")  # updates the label
    except ValueError:
        messagebox.showerror("Invalid input", "Please enter valid numbers")


window=Tk()
window.title("product calculator")
window.geometry("300x400")

label=Label(master=window,text="enter 2 numbers you want to find the product of",bg="pink",fg="white")
entry_box=Entry(window)
entry_box.pack(pady=5)
entry_box2=Entry(window)
entry_box2.pack(pady=5)

btn=Button(window,text="Enter",bg="pink",fg="white",command=calculate_product)
btn.pack(pady=10)

result_label = Label(window, text="Product: ")
result_label.pack(pady=5)

window.mainloop()