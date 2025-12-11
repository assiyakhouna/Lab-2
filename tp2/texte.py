# Analyse de texte utilisateur

texte = input("Entrez un mot ou une phrase : ")

longueur = len(texte)
maj = texte.upper()
minu = texte.lower()
inverse = texte[::-1]

# Tester palindrome (ignorer espaces et majuscules)
clean = texte.replace(" ", "").lower()
is_palindrome = (clean == clean[::-1])

print(f"\nLongueur : {longueur}")
print(f"Majuscules : {maj}")
print(f"Minuscules : {minu}")
print(f"Inversion : {inverse}")

if is_palindrome:
    print("👉 C'est un palindrome !")
else:
    print("👉 Ce n'est pas un palindrome.")

# Bonus :
nouveau = texte.upper()  # nouvelle variable
print("\nOriginal :", texte)
print("Modifié  :", nouveau)
