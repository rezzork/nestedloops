num = input("enter a 4 digit number : ")
if len(num)==4:
    mid = len(num)//2
    midOne = int(num[mid-1])
    midTwo = int(num[mid])
    print(f"product of mid digits {midOne}*{midTwo} = {midOne*midTwo}")
else:
    print("its not a four digit number, do better and try again")
