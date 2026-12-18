count=5
newlist=[]
for i in range(0,count+1):
    n =int(input("Enter the number"))
    if n%2==0:
        newlist.append(n)
print(newlist)