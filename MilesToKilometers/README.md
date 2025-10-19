# Mile to Kilometer Converter 🛣️

A simple Python program with a graphical interface (Tkinter) that converts miles to kilometers.

## 📘 Description

This is a beginner-friendly GUI project built using Python’s **Tkinter** library.  
The app allows the user to input a distance in miles and convert it to kilometers by pressing a single button.

## 🧮 Formula

1 mile = 1.609 kilometers

## 💻 How It Works

1. The user enters a number of miles into the text box.
2. After clicking the **"Calculate"** button, the program:
   - Retrieves the input value,
   - Converts miles to kilometers,
   - Displays the result in the label on the right.

## 🧠 Example

Input: 10
Output: Miles is equal to 16.09 Km

## 🧩 Code

```python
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
⚙️ Requirements
Python 3.x

Tkinter (comes preinstalled with Python)

▶️ How to Run
Save the code as main.py

Open a terminal in the file directory

Run:
python main.py
A small window will open. Enter a number of miles and click Calculate.

🧰 Author
Created by Kamil Starmach as a simple Tkinter learning project.