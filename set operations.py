
"""fruits=("banana","apple","kiwi","pomogranate")
(red,*green,blue)=fruits
print(red)
print(green)
print(blue)
value={1,2,3,4,"python",5,6}
print(value)
for i in value:
    print(i)
    print(type(i))
v=set()
print(v)
 
months={"januvary","Augest","September","October"}
print("Moths :",months)
months.add("june")
months.add("july")
months.add("februvary")
print("Add :",months)
months.update(["januvary","februvary","june","july","Augest","September","October"])
print("Update :",months)
months.discard("novenber")
print("discard :",months)
months.remove("june")
print("Remove :",months)

numbers={1,2,3,4,5,6,7}
numbers1={1,2,3,4,8,9,10}
print("intersection method :",numbers.intersection(numbers1))
print("intersection symbol :",numbers&numbers1)
print("union method :",numbers.union(numbers1))
print("union symbols :",numbers&numbers1)
print("difference symbol :",numbers-numbers1)
print("difference methos :",numbers.difference(numbers1))
print("symmetric difference symbol :",numbers^numbers1)
print("symmetric difference method :",numbers.symmetric_difference(numbers1))"""
"""
print("///Task 1 ///")
fruits={"apple","banana","mango","orange","watermelon"}
print("fruits :",fruits)

print("///Task 2 ///")
colours={"red","green","blue","yellow"}
colours.add("rose")
colours.add("black")
print("update :",colours)

print("///Task 3 ///")
numbers={1,2,3,4,5}
numbers.remove(3)
numbers.discard(5)
print("numbers :",numbers)

print("///Task 4 ///")
programming_language={"python","java","c","c++"}
language=str(input("enter the language :"))
if language in programming_language:
    print("it is exixt")
else:
    print("not exixt")

print("///Task 5 ///")
city={"aluva","ernakulam","edapally","palarivattam","kalady","chowara"}
print("length :",len(city))

print("///Task 6///")
students_in_python={"farhana","gouri","dilna","saifu","mubi"}
students_in_java={"zehra","afna","gouri","mubi","ashwini","sanush"}
print("union symbol :",students_in_python|students_in_java)
print("union method :",students_in_python.union(students_in_java))

print("///Task 7 ///")
students_in_python={"farhana","gouri","dilna","saifu","mubi"}
students_in_java={"zehra","afna","gouri","mubi","ashwini","sanush"}
print("intersection symbol :",students_in_python&students_in_java)
print("intersection method :",students_in_python.intersection(students_in_java))

print("///Task 8///")
students_in_python={"farhana","gouri","dilna","saifu","mubi"}
students_in_java={"zehra","afna","gouri","mubi","ashwini","sanush"}
print("difference symbol :",students_in_python-students_in_java)
print("difference method :",students_in_python.difference(students_in_java))

print("///Task 9///")
students_in_python={"farhana","gouri","dilna","saifu","mubi"}
students_in_java={"zehra","afna","gouri","mubi","ashwini","sanush"}
print("symmetricdifference symbol :",students_in_python^students_in_java)
print("symmetricdifference method :",students_in_python.symmetric_difference(students_in_java))

print("///Task 10///")
marks = [45, 56, 45, 78, 90, 56, 89]
marks1=set({45, 56, 45, 78, 90, 56, 89})
print(marks1)

print("///Task 11///")
n=[]
for i in range(1,9):
    num=int(input("enter the number :"))
    n.append(num)
    num1=set(n)
    print(num1)
print()"""

print("///Task 12///")
even={1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20}
even1=set()
for i in even:
    

    