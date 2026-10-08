#1,2
température = float(input("Entrez la température en degrés Celsius : "))
if température < 0:
    print("gel")
elif température < 15:
    print("froid")
elif température < 25:
    print("doux")
else:
    print("chaud")

#3,4
année = int(input("Entrez une année : "))
if année % 4 == 0 and année % 100 != 0 or année % 400 == 0:
    print(f"{année} est une année bissextile.")
else:
    print(f"{année} n'est pas une année bissextile.")









