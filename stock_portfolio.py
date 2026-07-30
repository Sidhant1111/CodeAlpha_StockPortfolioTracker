# =============================================================================
# Project: Stock Portfolio Tracker
# Internship: CodeAlpha Python Internship
# Author: Aashu Raj
# =============================================================================

import csv
import os

# ---------------------------------------------------------------------------
# Hardcoded dictionary of available stocks and their prices
# ---------------------------------------------------------------------------
STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 170,
    "MSFT": 420,
    "AMZN": 190,
    "NVDA": 130,
    "META": 500
}


def display_available_stocks():
    """
    Displays the list of available stocks and their current prices.
    """
    print("\n--- Available Stocks ---")
    for symbol, price in STOCK_PRICES.items():
        print(f"{symbol}: ${price}")
    print("------------------------")


def get_stock_input():
    """
    Prompts the user to enter a stock symbol and quantity.
    Returns a tuple (symbol, quantity) or (None, None) if the user types 'done'.
    Includes robust error handling and validation.
    """
    while True:
        # Prompt for stock symbol
        symbol = input("\nEnter stock symbol (or 'done' to finish): ").strip().upper()
        
        # Check if the user wants to finish
        if symbol == 'DONE':
            return None, None
        
        # Validate empty input
        if not symbol:
            print("Error: Input cannot be empty. Please enter a valid stock symbol.")
            continue
            
        # Validate stock symbol exists
        if symbol not in STOCK_PRICES:
            print(f"Error: '{symbol}' is not a valid stock. Please choose from the available list.")
            continue
            
        # Prompt for quantity
        qty_input = input(f"Enter quantity for {symbol}: ").strip()
        
        # Validate empty quantity
        if not qty_input:
            print("Error: Quantity cannot be empty. Please enter a number.")
            continue
            
        # Validate quantity is a number and strictly positive
        try:
            quantity = int(qty_input)
            if quantity <= 0:
                print("Error: Quantity must be greater than zero.")
                continue
            return symbol, quantity
        except ValueError:
            print("Error: Quantity must be a whole number.")


def calculate_total(portfolio):
    """
    Calculates the total value of the portfolio.
    
    Args:
        portfolio (dict): A dictionary mapping stock symbols to quantities.
        
    Returns:
        int: The total value of all stocks in the portfolio.
    """
    total = 0
    for symbol, qty in portfolio.items():
        price = STOCK_PRICES[symbol]
        total += price * qty
    return total


def display_portfolio(portfolio):
    """
    Displays the portfolio summary in a professional format.
    
    Args:
        portfolio (dict): A dictionary mapping stock symbols to quantities.
    """
    print("\n" + "-" * 50)
    print(f"{'Stock':<10} {'Qty':<7} {'Price':<10} {'Value':<10}")
    print("-" * 50)
    
    for symbol, qty in portfolio.items():
        price = STOCK_PRICES[symbol]
        value = price * qty
        print(f"{symbol:<10} {qty:<7} ${price:<9} ${value:<9}")
        
    print("-" * 50)
    total_investment = calculate_total(portfolio)
    print(f"Total Investment: ${total_investment}")
    print("-" * 50)


def save_txt(portfolio):
    """
    Saves the portfolio summary to a text file (portfolio.txt).
    
    Args:
        portfolio (dict): A dictionary mapping stock symbols to quantities.
    """
    filename = "portfolio.txt"
    try:
        with open(filename, "w") as f:
            f.write("-" * 50 + "\n")
            f.write(f"{'Stock':<10} {'Qty':<7} {'Price':<10} {'Value':<10}\n")
            f.write("-" * 50 + "\n")
            
            for symbol, qty in portfolio.items():
                price = STOCK_PRICES[symbol]
                value = price * qty
                f.write(f"{symbol:<10} {qty:<7} ${price:<9} ${value:<9}\n")
                
            f.write("-" * 50 + "\n")
            total_investment = calculate_total(portfolio)
            f.write(f"Total Investment: ${total_investment}\n")
            f.write("-" * 50 + "\n")
        print(f"✅ Successfully saved to {filename}")
    except Exception as e:
        print(f"Error saving to {filename}: {e}")


def save_csv(portfolio):
    """
    Saves the portfolio summary to a CSV file (portfolio.csv).
    
    Args:
        portfolio (dict): A dictionary mapping stock symbols to quantities.
    """
    filename = "portfolio.csv"
    try:
        with open(filename, "w", newline='') as f:
            writer = csv.writer(f)
            # Write header
            writer.writerow(["Stock", "Qty", "Price", "Value"])
            
            # Write data rows
            for symbol, qty in portfolio.items():
                price = STOCK_PRICES[symbol]
                value = price * qty
                writer.writerow([symbol, qty, f"${price}", f"${value}"])
                
            # Write total
            total_investment = calculate_total(portfolio)
            writer.writerow(["Total Investment", "", "", f"${total_investment}"])
        print(f"✅ Successfully saved to {filename}")
    except Exception as e:
        print(f"Error saving to {filename}: {e}")


def main():
    """
    The main execution flow of the application.
    """
    print("=" * 50)
    print("    📈 WELCOME TO STOCK PORTFOLIO TRACKER 📈")
    print("=" * 50)
    
    while True:
        portfolio = {}
        display_available_stocks()
        
        print("\nBuild your portfolio by entering stock symbols and quantities.")
        
        while True:
            symbol, quantity = get_stock_input()
            if symbol is None:
                # User typed 'done'
                break
                
            # Add to portfolio (update quantity if stock already exists)
            if symbol in portfolio:
                portfolio[symbol] += quantity
            else:
                portfolio[symbol] = quantity
                
            print(f"-> Added {quantity} shares of {symbol} to your portfolio.")
            
        if portfolio:
            print("\nGenerating your portfolio summary...")
            display_portfolio(portfolio)
            save_txt(portfolio)
            save_csv(portfolio)
        else:
            print("\nNo stocks were added to the portfolio.")
            
        # Ask if the user wants to create another portfolio
        choice = input("\nDo you want to create another portfolio? (y/n): ").strip().lower()
        if choice != 'y':
            print("\nThank you for using Stock Portfolio Tracker. Goodbye!")
            break

# Entry point of the script
if __name__ == "__main__":
    main()
