# Predefined stock prices (as per the sample in the task)
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 2700,
    "AMZN": 3300,
    "MSFT": 300
}

# Function to calculate total investment
def calculate_investment(portfolio):

    total_value = 0
    for stock, quantity in portfolio.items():
        if stock in stock_prices:
            price = stock_prices[stock]
            total_value += price * quantity
        else:
            print(f"Warning: {stock} is not found in the price list.")
    return total_value

# Taking user input
portfolio = {}
print("Enter stock symbols and quantities (e.g., AAPL 3). Type 'done' to finish.\n")
while True:
    user_input = input("Stock and quantity: ")
    if user_input.lower() == 'done':
        break
    try:
        stock, qty = user_input.split()
        qty = int(qty)
        portfolio[stock.upper()] = qty
    except ValueError:
        print("Invalid input format. Please enter in the format: SYMBOL QUANTITY (e.g., AAPL 3)")

# Calculating total value
total = calculate_investment(portfolio)
print(f"\nTotal Investment Value: ${total}")

# Optional: Save to a file
save = input("Do you want to save the result to a file? (yes/no): ").strip().lower()
if save == "yes":
    filename = "portfolio_summary.txt"
    with open(filename, "w") as f:
        f.write("Stock Portfolio Summary\n")
        f.write("------------------------\n")
        for stock, qty in portfolio.items():
            price = stock_prices.get(stock, 0)
            f.write(f"{stock}: {qty} shares @ ${price} = ${price * qty}\n")
        f.write(f"\nTotal Investment Value: ${total}\n")
    print(f"Summary saved to {filename}")