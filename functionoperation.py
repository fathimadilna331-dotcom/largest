"""print("///Q 1///")
def fun_greet(name,message="Welcome"):
    print(message,name)
fun_greet(name="Dilna")

print("///Q 2///")
def largest(a,b):
    if a>b:
        return a
    else:
        return b
a=int(input("Enter the a :"))
b=int(input("Enter the b :"))
print("largest number is :",largest(a,b))

print("///Q 3///")
def factorial(n):
    fact=1
    for i in range(1,n+1):
        fact=fact*i
    return fact
n=int(input("Enter the number :"))
print("factorial :",factorial(n))"""

print("///Q 4///")
def is_prime(num):
    if num <= 1:
        return False

    for i in range(2, num):
        if num % i == 0:
            return False

    return True

num = int(input("Enter a number: "))

if is_prime(num):
    print("Prime Number")
else:
    print("Not Prime Number")

print("///Q 5///")
def count_vowels(text):
    count = 0
    vowels = "aeiouAEIOU"

    for i in text:
        if i in vowels:
            count = count + 1

    return count

text = input("Enter a string: ")
print("Total vowels =", count_vowels(text))

print("///Q 6///")
def reverse_string(text):
    rev = ""

    for i in text:
        rev = i + rev

    return rev

text = input("Enter a string: ")
print("Reversed string =", reverse_string(text))

print("///Q 7///")
def sum_of_digits(num):
    total = 0

    while num > 0:
        digit = num % 10
        total = total + digit
        num = num // 10

    return total

num = int(input("Enter a number: "))
print("Sum of digits =", sum_of_digits(num))

