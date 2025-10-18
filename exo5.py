motdepasse=input("entrez votre mot de passe")
inc=0
lettre=False
chiffre=False
for i in motdepasse:
    inc=inc+1
    if i.isalpha():
     lettre=True
    elif i.isdigit():
     chiffre=True
if inc>=8 and lettre and chiffre:
  print("Strong Password")
elif inc<8 or not ( lettre and   chiffre):
   print("Weak Password")
