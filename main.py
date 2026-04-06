import csv

print("\n\tWELCOME CODER!")

coders= []
with open('./data/coder.csv', 'r', newline='', encoding= 'utf-8') as file:
    read = csv.DictReader(file)
    for row in read:
        coders.append(row)
        
name = input("What is your name?: ")
city = input("What is your city?: ")
clan = input("What is your clan?: ")

coders.append({'name': name, 'city': city, 'clan': clan})

with open('./data/coder.csv', 'w', newline='', encoding= 'utf-8') as file:
    write = csv.DictWriter(file, fieldnames= ["name", "city", "clan"])
    write.writeheader()
    write.writerows(coders) #son varios asi que es writerowS, con s.

with open('./data/coder.csv', 'r', newline='', encoding= 'utf-8') as file:
    write = csv.DictReader(file, fieldnames= ["name", "city", "clan"])
    write.writeheader()
    write.writerows(coders)

#Hasta ahora lo que ingresamos lo muestra comu titulo en la tabla
#Con un método podemos poner por defecto los títulos con el método .writeheader()
#.writerow()

