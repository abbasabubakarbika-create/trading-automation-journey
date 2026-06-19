import yfinance as yf
import matplotlib.pyplot as plt

# Fetch EUR/USD data
data = yf.download("EURUSD=X", period="1mo", interval="1d")

# Print the data
print(data.tail())

# Plot it
data['Close'].plot(title="EUR/USD Last 30 Days")
plt.savefig("eurusd_chart.png")
print("Chart saved as eurusd_chart.png")
