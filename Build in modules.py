"""
print("///Set 1///")
print("///Q 1///")
import datetime
x=datetime.datetime.now()
print(x)

print("///Q 2///")
import datetime
y=datetime.datetime.now()
x=datetime.datetime(2026,8,13)
z=x-y
print(z)
"""
print("///Q 3///")
import datetime
x=datetime.datetime(2004,8,13)
y=datetime.datetime.now()
print(x.strftime("%y"))
print(y.strftime("%y"))
z=y-x
print(z)
w=360
r=z/w
print(r)
"""
print("///Set 2///")
print("///Q 1///")
import statistics
student_marks=[22,24,34,53,18,79,89,59,80]
x=statistics.mean(student_marks)
print("Mean of Student mark",x)
print("Meadian of Student marks %s" % (statistics.median(student_marks)))

print("///Q 2///")
import statistics
monthly_sales=[1200,1500,1300,1100,1600,1700,1900]
x=statistics.mean(monthly_sales)
print("Average ",x)
print("highest value :",max(monthly_sales))
print("lowest value :",min(monthly_sales))

print("///Q 3///")
import statistics
employe_salaries=[1100,1200,1300,1400,1500]
print("standard deviation:%s"%(statistics.stdev(employe_salaries)))

print("///Q 4///")
import statistics
class1=[22,34,45,66,80]
class2=[24,54,76,80,56]
x=statistics.mean(class1)
print("Average mark of class 1",x)
y=statistics.mean(class2)
print("Average mark of class 2",y)
if x>y:
    print("class 1 performed better",x)
else:
    print("class 2 performed better",y)

print("///Q 5///")
import statistics
height_of_students=[2.3,4.5,5.5,6.5,7.6]
x=statistics.mean(height_of_students)
print("height",x)
print("median of height :%s"%(statistics.median(height_of_students)))
"""
