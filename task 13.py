#name =str(input("Enter the name :"))
#if len(name)>=3:
 #   if name.endswith("ing"):
  #      name=name+"ly"
   #     print(name)
    #else:
     #   name=name+"ing"
      #  print(name)
#else:
 #  print(name)
"""n=int(input("Enter the number"))
n1=str(n)
count=len(n1)
sum=0
a=n
while(n>0):
    d=n%10
    sum=sum+d**count
    n=n//10
if sum==a:
    print("it is armstrong")
else:
    print("it is not armstrong")"""
n=int(input("Enter the number :"))
sum=0
a=n
while n>0:
    d=n%10
    fact=1
    i=1
    while i<=d:
       fact=fact*i
       i=i+1
    sum=sum+fact
    n=n//10
if sum==a:
    print("strongest number")
else:
    print("not strongest number")


