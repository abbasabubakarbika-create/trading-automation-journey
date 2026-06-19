def check_signal(current_price, previous_price):
        if current_price> previous_price:
                return "Buy"
        elif current_price< previous_price:
                return "sell"
        else:
                return "Wait"

signal1 = check_signal(1.1629,1.1580)
print("signal 1:",signal1)

signal2 = check_signal(1.1500, 1.1580)
print("Signal 2:", signal2)

signal3 = check_signal(1.1580, 1.1580)
print("Signal 3:", signal3)

def calculate_position_size(balance, risk_percent, entry, stop_loss):
    risk_amount = balance * (risk_percent / 100)
    pip_risk = abs(entry - stop_loss)
    position_size = risk_amount / pip_risk
    return round(position_size, 2)

size = calculate_position_size(10000, 1, 1.1629, 1.1580)
print("Position size:", size)
