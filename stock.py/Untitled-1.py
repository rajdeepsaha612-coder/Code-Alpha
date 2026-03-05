
# Hardcoded stock prices (you can modify these)
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 130
}

portfolio = {}
total_value = 0

print("Enter your stocks (type 'done' to finish)\n")

# Taking user input
while True:
    stock = input("Enter stock name: ").upper()
    
    if stock == "DONE":
        break
    
    if stock not in stock_prices:
        print("Stock not found in price list. Try again.\n")
        continue
    
    quantity = int(input("Enter quantity: "))
    portfolio[stock] = quantity

# Calculating total investment value
print("\n----- Portfolio Summary -----")
for stock, qty in portfolio.items():
    value = qty * stock_prices[stock]
    total_value += value
    print(f"{stock}: {qty} shares × ${stock_prices[stock]} = ${value}")

print(f"\nTotal Investment Value = ${total_value}")

# Option to save file
save_option = input("\nDo you want to save the result? (yes/no): ").lower()

if save_option == "yes":
    file_type = input("Save as (txt/csv): ").lower()
    
    if file_type == "txt":
        with open("portfolio.txt", "w") as f:
            f.write("Portfolio Summary\n")
            for stock, qty in portfolio.items():
                value = qty * stock_prices[stock]
                f.write(f"{stock}: {qty} × {stock_prices[stock]} = {value}\n")
            f.write(f"\nTotal Investment Value = {total_value}")
        print
