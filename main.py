print("Welcome to the tip calculator!")
bill = float(input("What was the total bill? $"))
tip = int(input("What percentage tip would you like to give? 10% 12% 15% "))
total_number_of_guests = int(input("How many people are to split the bill?"))
tip_percentage = (tip/100)
tip_amount = bill * tip_percentage
total_bill = bill + tip_amount
individual_bill = round(total_bill/total_number_of_guests, 2)
print(f"Each guest is to pay $ {individual_bill}")
