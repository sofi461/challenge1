x=int(input("entrez x"))
y=int(input("entrez y"))
x=x+y
y=x-y
x=x-y
if x>y:
    print("x est superieur à y")
elif x==y:
     print("x et y sont egaux")
else:
 print("x est inferieur a y")
