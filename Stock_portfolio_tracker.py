STOCK_PRICES = {
    "TATA STEEL": 180,
    "MAHINDRA FINANCE": 250,
    "RELIANCE DIGITAL": 140,
    "JONDAL STEEL": 330,
    "HDFC BANK": 2500,
    "INFOSYS": 1500,
    "TCS": 3500,
    "ICICI BANK": 700,
    "ADANI PORTS": 800,
    "LARSEN & TOUBRO": 2000,
    "HINDUSTAN UNILEVER": 2200,
    "ITC": 250,
    "MARUTI SUZUKI": 7000,
    "AXIS BANK": 900,
    "BAJAJ AUTO": 4000,
    "HCL TECHNOLOGIES": 1000,
    "WIPRO": 500,
    "SUN PHARMACEUTICALS": 700,
    "ASIAN PAINTS": 3000,
    "NESTLE INDIA": 17000,
    "BRITANNIA INDUSTRIES": 3500,
    "HERO MOTOCORP": 3000,
}


def get_quantity(stock_name):
    while True:
        quantity_text = input(f"Enter quantity for {stock_name}: ").strip()

        try:
            quantity = int(quantity_text)
            if quantity < 0:
                print("Quantity cannot be negative. Please try again.")
            else:
                return quantity
        except ValueError:
            print("Please enter a valid whole number.")


def save_portfolio(portfolio, total_value, filename="portfolio_results.txt"):
    with open(filename, "w") as file:
        file.write("Stock Portfolio Summary\n")
        file.write("-----------------------\n")

        for stock_name, details in portfolio.items():
            file.write(
                f"{stock_name}: {details['quantity']} shares x "
                f"Rs.{details['price']} = Rs.{details['value']}\n"
            )

        file.write("-----------------------\n")
        file.write(f"Total Investment Value: Rs.{total_value}\n")


def main():
    portfolio = {}

    print("Stock Portfolio Tracker")
    print("Available stocks:", ", ".join(STOCK_PRICES.keys()))
    print("Type 'done' when you have finished entering stocks.\n")

    while True:
        stock_name = input("Enter stock symbol: ").strip().upper()

        if stock_name == "DONE":
            break

        if stock_name not in STOCK_PRICES:
            print("Stock not found. Please choose from the available stocks.")
            continue

        quantity = get_quantity(stock_name)
        price = STOCK_PRICES[stock_name]

        if stock_name in portfolio:
            portfolio[stock_name]["quantity"] += quantity
        else:
            portfolio[stock_name] = {
                "quantity": quantity,
                "price": price,
                "value": 0,
            }

        portfolio[stock_name]["value"] = portfolio[stock_name]["quantity"] * price

        print(
            f"{stock_name}: {portfolio[stock_name]['quantity']} total shares x "
            f"Rs.{price} = Rs.{portfolio[stock_name]['value']}\n"
        )

    print("\nPortfolio Summary")
    print("-----------------")

    if not portfolio:
        print("No stocks were entered.")
    else:
        total_value = 0

        for stock_name, details in portfolio.items():
            total_value += details["value"]
            print(
                f"{stock_name}: {details['quantity']} shares x "
                f"Rs.{details['price']} = Rs.{details['value']}"
            )

        print("-----------------")
        print(f"Total Investment Value: Rs.{total_value}")

        save_choice = input("\nSave results to a text file? (yes/no): ").strip().lower()
        if save_choice == "yes" or save_choice == "y":
            save_portfolio(portfolio, total_value)
            print("Results saved to portfolio_results.txt")


if __name__ == "__main__":
    main()
