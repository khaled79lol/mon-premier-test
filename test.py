x=int(input("donner un entier pour calculer son factorielle ="))

while not (5<=x<=15) :
  x=int(input("donner un entier pour calculer son factorielle ="))
return(fact(x))

def fact(x):
  res=1
  for i in range(2,x) :
    res=res*i
  return res 
