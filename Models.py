"""print("///Q 1///")
name=["Dilna","Farhana","Gouri"]
for index, value in enumerate(name):
    print(index,value)

print("///Q 2///")
names=["Dilna","Farhana","Gouri"]
scores=[80,79,78]
for name,score in zip(names,scores):
    print(f"{names} scored{scores}")

print("///Q 3///")
zipped=[("Dilna",80),("Farhana",79),("Gouri",78)]
name,score=zip(*zipped)
print(name)
print(score)

print("///Q 4///")
a=[1,2,3,4,5,6,7,8]
def double(val):
    return val*2
res=list(map(double,a))
print(res)

print("///Q 5///")
def is_even(x):
    return x%2==0
numbers=[1,2,3,4,5,6,7,8,9,10]
even_numbers=filter(is_even,numbers)
print(list(even_numbers))

print("///Q 6///")
num=[5,3,4,6,2,8,1,9]
sorted1=sorted(num)
print(sorted1)

print("///Q 7///")
num=[2,4,1,5,7,9,8]
print(list(reversed(num)))

print("///Q 8///")
name=["Dilna","Farhana","Gouri","sumi"]
for index,value in enumerate(name,start=101):
    print(index,value) 
    """
print("///Q 9///")

