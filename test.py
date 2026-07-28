x=int(input("donner un entier pour calculer son factorielle ="))

while not (5<=x<=15) :
  x=int(input("donner un entier pour calculer son factorielle ="))
return("La factorielle est :",fact(x))

def fact(x):
    res = 1
    for i in range(2, x + 1):  
        res = res * i
    return res
