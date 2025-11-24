stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 155,
    "MSFT": 320
}

portfolio = {}
total_value = 0

print("Available stocks amd prices:")
for stock, price in stock_prices.items():
    print(f"{stock} : ${price}")

print("\nEnter 'done' to finish.\n")

while True:
    stock_name = input("Enter stock symbol: ").upper()
    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("Stock not found! Try again.")
        continue

    quantity = int(input(f"Enter quantity for {stock_name}: "))
    portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity

print("\n----- Portfolio Summary -----")
for stock, qty in portfolio.items():
    value = stock_prices[stock] * qty
    total_value += value
    print(f"{stock} ({qty} shares) - ${value}")

print("--------------------------------")
print(f"Total Investment Value = ${total_value}")

save = input("Save result to a file? (yes/no): ").lower()

if save == "yes":
    filename = "portfolio_result.txt"
    with open(filename, "W") as f:
        f.write("Stock Portfolio Summary\n")

f.write("---------------------------\n")
for stock, qty in portfolio.items():
    value = stock_prices[stock] *qty
    f.write(f"{stock} ({qty}shares) - ${value}\n")

f.write("---------------------------\n")
f.write(f"Total Investment Value = ${total_value}\n")
print(f"Saved successfully to {filename}")
            
