# Stock Portfolio Tracker

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 320,
    "AMZN": 150
}

total_investment = 0
portfolio = {}

# Number of different stocks
n = int(input("Enter the number of stocks: "))

# Get stock details from user
for i in range(n):
    stock_name = input("\nEnter stock name: ").upper()

    if stock_name in stock_prices:
        quantity = int(input("Enter quantity: "))
        investment = stock_prices[stock_name] * quantity
        portfolio[stock_name] = (quantity, investment)
        total_investment += investment
    else:
        print("Stock not available in price list!")

# Display portfolio
print("\n----- Stock Portfolio -----")
for stock, details in portfolio.items():
    print(f"{stock} - Quantity: {details[0]}, Investment: ${details[1]}")

print(f"\nTotal Investment Value = ${total_investment}")

# Optional: Save result to a text file
choice = input("\nDo you want to save the report? (yes/no): ").lower()

if choice == "yes":
    with open("portfolio_report.txt", "w") as file:
        file.write("Stock Portfolio Report\n")
        file.write("-------------------------\n")
        for stock, details in portfolio.items():
            file.write(f"{stock} - Quantity: {details[0]}, Investment: ${details[1]}\n")
        file.write(f"\nTotal Investment Value = ${total_investment}")

    print("Report saved as 'portfolio_report.txt'")
else:
    print("Report not saved.")