var=0
while var !="S":
    print("saisissez 1 pour additionner num1 et num2")
    print("saisissez 2 pour soustraire num2 et num1")
    print("saisissez 3 pour multiplier num1 et num2")
    print("saisissez 4 pour divisez num1 par num2")
    print("saisissez S pour quitter le programme ")
    var=input("donnez votre choix :")
    if var =="1":
     num1=int(input("entrez le numero1"))
     num2=int(input("entrez le numero2"))
     print(num1+num2)
    elif var =="2":
     num1=int(input("entrez le numero1"))
     num2=int(input("entrez le numero2"))
     print(num2-num1)
    elif var =="3":
     num1=int(input("entrez le numero1"))
     num2=int(input("entrez le numero2"))
     print(num1*num2)
    elif var=="4":
     num1=int(input("entrez le numero1"))
     num2=int(input("entrez le numero2"))
     print(num1/num2)
    elif var=="S":
        pass
    else:
        print("erreur")
print("bye")