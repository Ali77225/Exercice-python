températures = [12.5, 14, 9.5, 17, 21, 19.5, 11]
#1
moyenne = sum(températures) / len(températures)
print(f"La moyenne des températures est : {moyenne:.2f}")

print(f"La température minimale est : {min(températures)}")
print(f"La température maximale est : {max(températures)}")

#2
day_temp_eleve = [] 
for temp in températures:
    if temp > 15:
        day_temp_eleve.append(temp)

print(len(day_temp_eleve))

#3
température_farhenheit = []
for température in températures:
    temp_f = température * 9 / 5 + 32
    température_farhenheit.append(temp_f)
print(température_farhenheit)

#4
for j, temp in enumerate(températures):
    print(f"Jour {j + 1}: {temp}")