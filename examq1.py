print("///Question 1///")
var1 = [5,4,1,3,2] 
var2 = [6,8,4,7,5] 
var1=set(var1)
var2=set(var2)
var3=var1^var2
newlist=list(var3)
print(newlist)

print("///Question 2///")
count1=0
count2=0
for i in range(100,201):
    if i%3==0:
        if i%5==0:
            count2=count2+1
