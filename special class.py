#units = int(input("Enter the Units :"))
#if units <= 100:
 #   total_amount = units*2
  #  print(total_amount)
#elif units <= 200:
 #   total_amount =units*3
  #  print(total_amount)
#elif units >=200:
 #   total_amount = units*5
  #  print(total_amount)
#else:
 #   print("invalid")
customer_name = str(input("Enter the Name :"))
total_purchase_amount = int(input("Enter the Amount :"))
customer_type =(input("You are a premium custemer(yes/no)"))
if customer_type == "yes":
    if total_purchase_amount >= 10000:
        d=20
        discount = total_purchase_amount*d/100
        print(discount)
    elif total_purchase_amount >= 5000:
        D=15
        discount = total_purchase_amount*D/100
        print(discount)
else:
    discount = total_purchase_amount*d1/100
    print(discount)
if customer_type == "no":
    if total_purchase_amount >= 10000:
       print("10% Discount")
    elif total_purchase_amount >=5000 and total_purchase_amount <=10000:
       print("5% Discount")
else:
    print("No Discount")

    


