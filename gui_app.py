from tkinter import *
from tkinter import messagebox
from joblib import load
import numpy as np

regr = load("model.joblib")
scaler = load("scaler.joblib")

def Predict():
    noE.delete(0, END)
    no2E.delete(0, END)
    o3E.delete(0, END)
    pm10E.delete(0, END)
    
    try:
        arr = np.array([[float(tempE.get()), float(humE.get()), float(pressE.get())]])
        arr_scaled = scaler.transform(arr)
        pr = regr.predict(arr_scaled)
        
        noE.insert(0, round(pr[0][0], 2))
        no2E.insert(0, round(pr[0][1], 2))
        o3E.insert(0, round(pr[0][2], 2))
        pm10E.insert(0, round(pr[0][3], 2))
        
    except ValueError:
        messagebox.showinfo("Wrong Value", "Please enter float values!")

root = Tk()
root.title('Predict Value')
root.resizable(0, 0)

Label(root, text="Temp(C)").grid(row=0)
Label(root, text="Hum(%)").grid(row=1)
Label(root, text="Press(hPa)").grid(row=2)
Label(root, text="NO(ug/m3)").grid(row=3)
Label(root, text="NO2(ug/m3)").grid(row=4)
Label(root, text="Ozone(ug/m3)").grid(row=5)
Label(root, text="PM10(ug/m3)").grid(row=6)

Label(root, text="NO/NO2 norm is:%d" % 200).grid(row=3, column=2)
Label(root, text="O3 norm is:%d" % 200).grid(row=5, column=2)
Label(root, text="PM10 norm is:%d" % 50).grid(row=6, column=2)

tempE = Entry(root)
tempE.grid(row=0, column=1)
humE = Entry(root)
humE.grid(row=1, column=1)
pressE = Entry(root)
pressE.grid(row=2, column=1)
noE = Entry(root)
noE.grid(row=3, column=1)
no2E = Entry(root)
no2E.grid(row=4, column=1)
o3E = Entry(root)
o3E.grid(row=5, column=1)
pm10E = Entry(root)
pm10E.grid(row=6, column=1)

b = Button(root, text="Predict", command=Predict)
b.grid(row=7, columnspan=2)

root.mainloop()