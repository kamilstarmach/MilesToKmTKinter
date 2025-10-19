from tkinter import *

window = Tk()
window.title("Mile to Km Converter")
window.minsize(width=400, height=100)

def miles_to_km():
    miles = float(insert_miles.get())
    km = miles * 1.609
    text.config(text=f"Miles is equal to {km} Km")


insert_miles = Entry(width=5)
insert_miles.grid(row=1, column=2)
text = Label(text=f"Miles is equal to 0 Km", font=("Arial", 12, "bold"))
text.grid(row=1, column=3)
calculate_button = Button(text="Calculate", command=miles_to_km)
calculate_button.grid(row=3, column=2)




window.mainloop()

