from tkinter import *

def miles_to_km():
    miles = float(miles_input.get())
    km = round(miles * 1.609)
    kilometer_result.config(text=km)

window = Tk()
window.title("Miles to Kilometer Convertor")
window.config(padx=30, pady=30)

miles_input = Entry(width=10)
miles_input.grid(row=0, column=1)

miles_label = Label(text="Miles")
miles_label.grid(row=0, column=2)

is_equal_to_label = Label(text="is equal to")
is_equal_to_label.grid(row=1, column=0)

kilometer_result = Label(text="0")
kilometer_result.grid(row=1, column=1)

kilometer_label = Label(text="km")
kilometer_label.grid(row=1, column=2)

calculate_button = Button(text="Calculate", command=miles_to_km)
calculate_button.grid(row=2, column=1)



window.mainloop()