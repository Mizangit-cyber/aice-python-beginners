naira_dollar = 0.00072
naira_pound = 0.00052

you = float(input("How Much Do You Have: "))
dolls = naira_dollar * you
pounds = naira_pound * you

print(f"You Have {dolls:,.2f} dollars and {pounds:,.2f} pounds")

if pounds >= 50000:
 print("you na boss")
else:
 print("You dey try")
