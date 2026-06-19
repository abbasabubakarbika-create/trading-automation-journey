# Lesson 3b - Multiple Conditions

current_price = 1.1629
ma_20 = 1.1600
ma_50 = 1.1550

if current_price > ma_20 and current_price > ma_50:
    print("Strong BUY - price above both averages")
elif current_price > ma_20 and current_price < ma_50:
    print("Weak BUY - price above short average only")
elif current_price < ma_20 and current_price > ma_50:
    print("Weak SELL - price below short average only")
else:
    print("Strong SELL - price below both averages")
