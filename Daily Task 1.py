bill_amount = float(input("enter a number"))
is_senior_citizen = (input("Are you senior citizen (Yes/No) :"))
if (bill_amount > 5000) :
    print("The coustemer is eligible for a discount")
    if (is_senior_citizen == "Yes" ) :
        print("20% Discount Applied")
    else :
        print("10% Discount Applied")
else :
    print("No Discount")
