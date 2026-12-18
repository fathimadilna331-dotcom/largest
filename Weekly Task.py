coustemername = "Ashkar"
coustemerid = 1
productname = "AC"
productprice = 16990
quantitypurchased = 1 
discoundpercentage = 10 
coustomermembershipstatus = "Active"
print("Coustemer Name :",coustemername)
print("Coustemer ID :",coustemerid)
print("Product Name :",productname)
print("Product Price",productprice)
print("Quantity Purchased",quantitypurchased)
print("Discount Percentage",discoundpercentage)
print("Coustemer Member Ship Status :",coustomermembershipstatus)
print("DATA TYPES")
print("Coustemer Name :",(type(coustemername)))
print("Coustemer ID :",(type(coustemerid)))
print("Product Name",(type(productname)))
print("Product Price",(type(productname)))
print("Quantity Purchased",(type(quantitypurchased)))
print("Discount Percentage",(type(discoundpercentage)))
print("Coustemer Member Ship Status",(type(coustomermembershipstatus)))
print("CREATE NEW VARIABLES")
print("Coustermer ID :",coustemerid)
coustemerid1 = str(coustemerid)
print("Coustemer id :",(type(coustemerid1)))
print("Product Price :",productprice)
productprice1 = float(productprice)
print("Product price :",productprice1)
print("Quantity Purchased :",quantitypurchased) 
quantitypurchased1 = str(quantitypurchased)
print("Quantity Purchased :",quantitypurchased1)
print("------BILL DETAILS------")
total_cost = productprice*quantitypurchased
discount_amount = total_cost - discoundpercentage/100
final_amount = total_cost - discount_amount
purchaising_two_times = productprice*(quantitypurchased*2)
average_cost = total_cost/quantitypurchased
whole_number_cost = total_cost // quantitypurchased
remainder_amount = total_cost % quantitypurchased
special_price_score = total_cost **2
print("Total Cost :",total_cost)
print("Discount Amount :",discount_amount)
print("Final Amount :",final_amount)
print("Purchaising Two Times :",purchaising_two_times)
print("Average Cost :",average_cost)
print("Whole Number Cost :",whole_number_cost)
print("Remainder Cost :",remainder_amount)
print("Special Price Score :",special_price_score)
print("------COMPARISION REPORT------")
print("Product Price > Discount Percentage :",productprice > discoundpercentage)
print("Quantity Purchased < Discount Percentage :",quantitypurchased < discoundpercentage)
print("Total Cost == Final Amount :",total_cost == final_amount)
print("Quantity Purchased >= 5 :",quantitypurchased >= 5)
print("Quantity Purchased != 10 :",quantitypurchased !=10)





