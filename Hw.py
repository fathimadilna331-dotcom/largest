print("///PATTERN REVERSE///")
for i in range(1,8):
     print(" "*(8-i)+"*"*i)

print("///PATTERN NUMBER///")
for i in range(1,6):
    for j in range(1,i):
      print(j,end="")
    print(i)

print("///MARKS///")
marks=int(input("Enter the marks :"))
if marks>=90 and marks<=100:
    print("A Grade")
elif marks>=80 and marks<=90:
    print("B Grade")
elif marks>=70 and marks<=80:
    print("C Grade")
elif marks>=60 and marks<=70:
    print("D Grade")
elif marks<=60 and marks<=0:
    print("Fail")
else:
    print("Invalid Marks")

print("///COUNT///")
sentence=str(input("Enter the sentence :"))
count=0
for i in "aeiou":
    count=count+1
print("Vowels :",count)
for i in sentence:
    if i not in "aeiou": 
        count=count+1
print("Contants :",count)

print("///String///")
text=(input("Enter the name :"))
count=0
for i in text:
    count=count+1
print(count)

print("///PALLINDROME///")
a=str(input("enter a string"))
if a==a[::-1]:
    print("it is pallindrome")
else:
    print("it is not pallindrome")