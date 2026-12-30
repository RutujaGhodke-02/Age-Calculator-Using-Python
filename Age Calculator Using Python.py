from tkinter import *
from tkinter import messagebox
from datetime import date

window = Tk()
window.geometry('600x600')
window.title("Age Calculator")

def cal_age():
    try:
        today = date.today()
        birthdate = date(int(yearEntry.get()), int(monthEntry.get()), int(dayEntry.get()))

        age = today.year - birthdate.year - ((today.month, today.day) < (birthdate.month, birthdate.day))
        result_label.config(text=f'{nameValue.get()}, your age is {age}')
    except ValueError:
        messagebox.showerror("Error", "Invalid input! Please enter valid year, month, and day.")

def clear_data():
    nameEntry.delete(0, END)
    yearEntry.delete(0, END)
    monthEntry.delete(0, END)
    dayEntry.delete(0, END)
    result_label.config(text="")

Label(text='Name', font=(10)).grid(row=1, padx=80, pady=20)
Label(text='Year', font=(10)).grid(row=2, padx=80, pady=20) 
Label(text='Month', font=(10)).grid(row=3, padx=80, pady=20)
Label(text='Day', font=(10)).grid(row=4, padx=80, pady=20)

nameValue = StringVar()
yearValue = StringVar()
monthValue = StringVar()
dayValue = StringVar()

nameEntry = Entry(window, textvariable=nameValue, font=(10))
yearEntry = Entry(window, textvariable=yearValue, font=(10))
monthEntry = Entry(window, textvariable=monthValue, font=(10))
dayEntry = Entry(window, textvariable=dayValue, font=(10))

nameEntry.grid(row=1, column=1, pady=20)
yearEntry.grid(row=2, column=1, pady=20)
monthEntry.grid(row=3, column=1, pady=20)
dayEntry.grid(row=4, column=1, pady=20)

Button(text='Calculate Age', command=cal_age, font=(17)).grid(row=5, column=1, pady=20)
Button(text='Clear', command=clear_data, font=(17)).grid(row=7, column=1, pady=20)

result_label = Label(window, font=(12))
result_label.grid(row=6, column=1)

window.mainloop()
