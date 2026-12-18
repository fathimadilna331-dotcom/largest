employee_name=str(input("enter your name"))
attendance_percentage=float(input("enter your percentage"))
project_completed=int(input("how many project do you completed"))
is_team_lead=(input("are you in team work(yes/no"))
if attendance_percentage>=80 and project_completed>=5:
         if is_team_lead=="yes":
              print("Exellent Performance")
         else:
              print("Good Performance")
else:
         print("Need Improvement")
     
#percentage = float(input("enter your percentage"))
#family_income =int(input("enter your income"))
#has_backlogs = (input("are you have any backlogs(yes/no)"))
#if percentage>=90 and family_income<=300000:
        #if has_backlogs=="no":
            #print("Full scholarship")
        #else:
           # print("Scholarship rejected due to backlogs")
#elif percentage>=80:
    #print("Partial Scholarship")
#else:
    #print("Not eligible")        