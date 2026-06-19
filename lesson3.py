# lesson 3

current_price = 1.1500
previous_price = 1.1580


if current_price > previous_price:	
	print("Price went UP")
else:
	print("price went Down")
# Lesson 3 - Conditions

current_price = 1.1629
previous_price = 1.1629

if current_price > previous_price:
    print("Price went UP - BUY signal")
elif current_price < previous_price:
    print("Price went DOWN - SELL signal")
else:
    print("Price unchanged - WAIT")
