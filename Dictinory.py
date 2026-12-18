"""print("///Question 1///")
name ={
    "student_name":"Fathima Dilna ",
      "age":21,
      "course":"Data analyst"
      }
print(name)

print("///Question 2///")
country ={
        "india":"new delhi",
        "japan":"tokyo",
        "Australia":"Canberra",
        "Canada":"Ottawa",
        "Brazil":"Brasília"
}
x=country.values()
print(x)

print("///Question 3///")
product_details={
                "name":"Laptop",
                "price":45000,
                "stock":"limited stock"
}
x=product_details.get("price")
print(x)

print("///Question 4///")
product_details={
                "name":"Laptop",
                "price":45000,
                "stock":"limited stock"
}
x=product_details.keys()
print(x)
product_details["email"]="fathimadilna@gmail.com"
print(x)

print("///Question 5///")
product_details={
                "name":"Laptop",
                "price":45000,
                "stock":"limited stock"
}
product_details.update({"price":50000})
print(product_details)

print("///Question 6///")
product_details={
                "name":"Laptop",
                "price":45000,
                "stock":"limited stock"
}
product_details.pop("stock")
print(product_details)

print("///Question 7///")
product_details={
                "name":"Laptop",
                "price":45000,
                "stock":"limited stock"
}
product_details.popitem()
print(product_details)

print("///Question 8///")
product_details={
                "name":"Laptop",
                "price":45000,
                "stock":"limited stock"
}
del product_details["name"]
print(product_details)
print("///Question 9///")
product_details={
                "name":"Laptop",
                "price":45000,
                "stock":"limited stock"
}
if "name" in product_details:
    print("yes it exixt")

print("///Question 10///")
product_details={
                "name":"Laptop",
                "price":45000,
                "stock":"limited stock"
}
print(len(product_details))"""


print("///DICTIONARY LOOPS///")

print("///Question 1///")
name={
    "Dilna":70,
    "Farhana":43,
    "gouri":58,
    "zehra":46
    }
average_mark=sum(name.values())/len(name)
print(average_mark)
for x,y in name.items():
    if y>average_mark:
        print(x,y)

print("///Question 4///")
employee={
    "Anu": 25000,
    "Rahul": 35000,
    "Meera": 28000,
    "Akhil": 40000
}
for i in employee:
    if employee[i]<30000:
        employee[i]=employee[i]+employee[i]*15/100
print(employee)

"""print("///Question 2///")
product1={
    "shirt":320,
    "geans":500,
    "churithar":700
    }
product2={
    "face_wash":120,
    "moisteriser":200,
    "geans":430
}
product3=list(product1)
product4=list(product2)
x=product3.extend(product4)
y=dict(x)
print(y)"""

print("///Part 2///")
"""print("///Question 4///")
keys=["id","name","course","city"]
values=[101,"Anu","Python","Kollam"]
Dict="""

print("///Question 5///")
d={
    "A":25,
    "B":40,
    "C":15,
    "D":55,
    "E":60
}
d1=list(d.items())
if d1<30:
    print(d1)

        
        

print("///Question 3///")
products={
       "coconut oil":8,
       "milk":4,
       "curd":3,
       "mushroom":4,
       "egg":7,
       "tomato":10
}
for x,y in products.items():
    if y<5:
        print(x,y)

print("///Question 1///")
d={
    "india":"delhi",
    "japan":"tokyo",
    "france":"paris"
}
new={}
for i in d:
    new[d[i]]=i
print(new)
