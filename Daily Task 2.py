purchase_amount = float(input("enter the number"))
is_prime_member = (input("this is prime: (Yes / No)"))
if purchase_amount>3000:
    if is_prime_member=="Yes":
         print("Free Delivery + 15% Discount")
    else :
        print("Free Delivery + 5% Discount")
else :
    print("No Discount. Delivery Charges Apply")