saisie = input("Température à convertir (ex. 45F, 102C) : ")

valeur = float(saisie[:-1])
unite = saisie[-1].upper()

if unite == "F":
    celsius = (valeur - 32) * 5 / 9
    print(f"La température en Celsius est de {round(celsius)} degrés.")
elif unite == "C":
    fahrenheit = valeur * 9 / 5 + 32
    print(f"La température en Fahrenheit est de {round(fahrenheit)} degrés.")
else:
    print("Unité inconnue : terminez par C ou F.")