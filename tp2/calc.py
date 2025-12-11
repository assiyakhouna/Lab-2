# Mini-calculatrice

try:
    a = float(input("Donnez le premier nombre : "))
    b = float(input("Donnez le deuxième nombre : "))

    print("\nChoisissez une opération :")
    print("1. +")
    print("2. -")
    print("3. *")
    print("4. /")

    op = input("Votre choix (+ - * /) : ")

    if op == "+":
        result = a + b
    elif op == "-":
        result = a - b
    elif op == "*":
        result = a * b
    elif op == "/":
        if b == 0:
            print("Erreur : division par zéro.")
            exit()
        result = a / b
    else:
        print("Opérateur invalide !")
        exit()

    print(f"\n👉 Résultat : {a} {op} {b} = {result}")

except ValueError:
    print("Erreur : veuillez entrer des nombres valides.")
