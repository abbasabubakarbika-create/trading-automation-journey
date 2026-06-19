#mini bot - week 1 project


# account details

account_balance= 10000
risk_percent = 1
pair= "EURUSD"

print("Starting", pair, "analysis...")
print("Account balance: $", account_balance)
print("Risk per trade: ", risk_percent, "%")
print("----------------------------")

# Signal function
def check_signal(current_price, previous_price):
    if current_price > previous_price:
        return "BUY"
    elif current_price < previous_price:
        return "SELL"
    else:
        return "WAIT"
# Position size function
def calculate_position_size(balance, risk_percent, entry, stop_loss):
    risk_amount = balance * (risk_percent / 100)
    pip_risk = abs(entry - stop_loss)
    position_size = risk_amount / pip_risk
    return round(position_size, 2)


# Price data
prices = [1.1550, 1.1580, 1.1600, 1.1629, 1.1590, 1.1650]
stop_loss_distance = 0.0049

# Loop through prices
for i in range(1, len(prices)):
    current_price = prices[i]
    previous_price = prices[i-1]
    signal = check_signal(current_price, previous_price)

    if signal == "BUY":
        stop_loss = current_price - stop_loss_distance
        size = calculate_position_size(
            account_balance,
            risk_percent,
            current_price,
            stop_loss
        )
        print("Price:", current_price,
              "| Signal:", signal,
              "| Size:", size,
              "| Stop:", round(stop_loss, 4))
    elif signal == "SELL":
        print("Price:", current_price,
              "| Signal:", signal,
              "| Waiting for better entry")
    else:
        print("Price:", current_price,
              "| Signal: WAIT")
