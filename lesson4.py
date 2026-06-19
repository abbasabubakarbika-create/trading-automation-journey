# Lesson 4 - Loops

# While loop example
counter = 0

while counter < 6:
    print("Checking price... number ", counter)
    counter = counter + 1

print("Done checking")
# For loop example
prices = [1.1580, 1.1600, 1.1629, 1.1590, 1.1650]

for price in prices:
    print("Current price:", price)
#combo loop + condition

prices = [1.1580,1.1600,1.1629,1.1590,1.1650]
target_price = 1.1620

for price in prices:
        if price> target_price:

           print( price,"- ABOVE target - BUY signal")
        else:
               print(price,"- BELOW target - no signal")
