import os
os.system("cls")

horas = float(input("quantas horas voce estuda por dia ?"))

if horas < 2:
    print("Pouco estudo")
elif horas <= 4:
    print("Estudo medio")
else:
    print("Muito estudo")