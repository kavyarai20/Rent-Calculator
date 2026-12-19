rent=int(input("Enter your hostel/flat rent= "))
food=int(input("Enter the amount of food ordered= "))
electricity_spend=int(input("Enter the amount of electricity spend= "))
charge_unit=int(input("Enter the charge per unit of electricity= "))
persons=int(input("Enter the total number of person living in flat/hostel= "))

amt_paid_person=(rent+food+(electricity_spend*charge_unit))/persons
print(f'Each person have to pay {amt_paid_person} as rent ')