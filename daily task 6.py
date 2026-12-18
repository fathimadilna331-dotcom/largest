print("///PATTERN///")
for prime in range(1,9):
    is_prime = True
    if prime < 2:
        is_prime = False
    for i in range(2,prime):
       if prime%i==0:
           is_prime = False
    if is_prime:
        print("*" * (prime+1))
    else:
        print("*" * prime)

print("///VOWELS///")
text =(input("enter the name :"))
count = 0
for i in "aeiou":
       count = count+1
print(count)

print("//NO CONTANTS///")
text1 =(input("eneter the number :"))
count = 0
for i in text1:
    if i not in "aeiou":
        count = count+1
print(count)
 