# Conversion de températures

try:
    C = float(input("Entrez la température en Celsius : "))

    F = (C * 9/5) + 32
    K = C + 273.15

    print(f"\n{C}°C = {F:.2f}°F")
    print(f"{C}°C = {K:.2f}K")

except ValueError:
    print("Erreur : entrez une valeur numérique.")
