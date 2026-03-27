import csv

print("\n\tWELCOME CODER!")
name = input("What is your name?: ")
city = input("What is your city?: ")
clan = input("What is your clan?: ")

with open('./data/coder.csv', 'w', newline='', encoding= 'utf-8') as file:
    write = csv.DictWriter(file, fieldnames= ["name", "city", "clan"])
    write.writeheader()
    write.writerow({"name": name,"city": city, "clan": clan})
    
#Hasta ahora lo que ingresamos lo muestra comu titulo en la tabla
#Con un método podemos poner por defecto los títulos con el método .writeheader()
#.writerow()
