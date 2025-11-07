a = input("enter a word : ")
c = input("enter you own charector : ")
b = 0
d = 0
while(b < len(a)):
    if(a[b] == c ):
     d = d+1
    b = b + 1
print("the num of times this happend",c,"has occured",d)
print(" ")
if d == 0:
   print("invalid please enter again, charector does not exist")

