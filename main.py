import tkinter as tk
from tkinter import messagebox

window = tk.Tk()
window.title("BMI Calculator")
window.geometry("800x200")
window.resizable(False, False)  # pencereyi sabit boyutlu yap

# 2 label
weightLabel = tk.Label(window, text="Enter your weight\n(kg)", fg="red")
weightLabel.grid(row=0, column=1)

heightLabel = tk.Label(window, text="Enter your height\n(cm)", fg="red")
heightLabel.grid(row=0, column=3)

# 2 entry
weightEntry = tk.Entry(window, width=20)
weightEntry.grid(row=1, column=1)

heightEntry = tk.Entry(window, width=20)
heightEntry.grid(row=1, column=3)

# info labels
labels_texts = [
    ("UNDERWEIGHT\n<18.5", "blue"),
    ("NORMAL\n18.5-24.9", "green"),
    ("OVERWEIGHT\n25.0-29.9", "yellow"),
    ("OBESE\n30.0-39.9", "orange"),
    ("MORBIDLY\nOBESE\n>=40.0", "red")
]

for i, (text, color) in enumerate(labels_texts):
    info_label = tk.Label(window, text=text, font=("bold", 10), bg=color)
    info_label.grid(row=3, column=i, sticky="nsew", padx=1, pady=1)

# Her sütun eşit şekilde genişlesin
for i in range(5):
    window.grid_columnconfigure(i, weight=1)

# Satırı da esnek yap
window.grid_rowconfigure(0, weight=1)

# Result label (başta boş, sadece bir kez oluşturuluyor)
resultLabel = tk.Label(window, text="", font=("bold", 12))
resultLabel.grid(row=4, column=0, columnspan=5, pady=10)


# BMI hesaplama
def calculateBMI():
    value1 = weightEntry.get()
    value2 = heightEntry.get()

    try:
        weight = float(value1)
        height = float(value2) / 100
    except ValueError:
        messagebox.showerror("Hata", "Lütfen sayı girin!")
        return

    bmi = weight / (height ** 2)

    if bmi < 18.5:
        status = "Underweight"
    elif bmi < 25:
        status = "Normal"
    elif bmi < 30:
        status = "Overweight"
    elif bmi < 40:
        status = "Obese"
    else:
        status = "Morbidly Obese"

    # Tek seferde text güncelle
    resultLabel.config(text=f"BMI = {bmi:.2f} kg/m² ({status})")


# Calculate button
calculateButton = tk.Button(window, text="Calculate", fg="red", command=calculateBMI)
calculateButton.grid(row=2, column=2, pady=10)

window.mainloop()
