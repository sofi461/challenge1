val=0
while val != 3:
 print("Saisissez 1  pour convertir la température de Celsius en degrés Fahrenheit.")
 print("Saisissez 2 pour convertir la température de Celsius en degrés Kelvin.")
 print("Saisissez « 3 » pour quitter le programme.")
 val=int(input("entrez votre choix :"))
 if val==1:
   c=int(input("entrez une temperature en  Celcus"))
   print(c*1.8+32)
 elif val==2:
   c=int(input("entrez une temperature en  Celcus"))
   print(c+273,15)
 elif val==3:
   pass
 else:
   print("erreur veillez redonner un choix")
print("bye")