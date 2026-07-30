# Stock Portfolio Tracker 📈

**Project:** Stock Portfolio Tracker  
**Internship:** CodeAlpha Python Internship  
**Author:** Aashu Raj  

---

## Overview

The **Stock Portfolio Tracker** is a beginner-friendly, terminal-based Python application that allows users to create and manage a virtual stock portfolio. Users can select stocks from a predefined list, specify quantities, and view a professional summary of their investments. The application also automatically saves the portfolio data to both text and CSV files.

## Features

- **Predefined Stocks**: Built-in list of popular stocks (AAPL, TSLA, GOOGL, MSFT, AMZN, NVDA, META) with their current prices.
- **Interactive Input**: Users can continually add stocks and quantities until they type `done`.
- **Robust Validation**: Handles empty inputs, invalid stock symbols, negative/zero quantities, and non-numeric values gracefully.
- **Professional Display**: Prints a cleanly formatted table summarizing the stocks, quantities, prices, values, and total investment.
- **File Export**: Automatically generates `portfolio.txt` and `portfolio.csv` files containing the portfolio summary.
- **Looping Gameplay**: Users are prompted if they want to create another portfolio without restarting the application.

## Technologies Used

- **Python 3.x**: Core programming language.
- **Built-in Libraries**: Only standard Python libraries are used (`csv`, `os`), meaning no external dependencies (like `pip install`) are required.

## Folder Structure

```text
Stock-Portfolio-Tracker/
│── stock_portfolio.py     # Main application script
│── README.md              # Project documentation

Generated after execution:
│── portfolio.txt          # Exported text summary
│── portfolio.csv          # Exported CSV data
```

## How to Run

1. **Prerequisites**: Ensure you have Python installed on your system.
2. **Navigate**: Open your terminal or command prompt and change to the project directory:
   ```bash
   cd Stock-Portfolio-Tracker
   ```
3. **Execute**: Run the script using Python:
   ```bash
   python stock_portfolio.py
   ```
4. **Follow Prompts**: Follow the on-screen instructions to select stocks, enter quantities, and review your portfolio.

## Sample Output

```
==================================================
    📈 WELCOME TO STOCK PORTFOLIO TRACKER 📈
==================================================

--- Available Stocks ---
AAPL: $180
TSLA: $250
GOOGL: $170
MSFT: $420
AMZN: $190
NVDA: $130
META: $500
------------------------

Build your portfolio by entering stock symbols and quantities.

Enter stock symbol (or 'done' to finish): AAPL
Enter quantity for AAPL: 2
-> Added 2 shares of AAPL to your portfolio.

Enter stock symbol (or 'done' to finish): TSLA
Enter quantity for TSLA: 3
-> Added 3 shares of TSLA to your portfolio.

Enter stock symbol (or 'done' to finish): done

Generating your portfolio summary...

--------------------------------------------------
Stock      Qty     Price      Value     
--------------------------------------------------
AAPL       2       $180       $360      
TSLA       3       $250       $750      
--------------------------------------------------
Total Investment: $1110
--------------------------------------------------
✅ Successfully saved to portfolio.txt
✅ Successfully saved to portfolio.csv

Do you want to create another portfolio? (y/n): n

Thank you for using Stock Portfolio Tracker. Goodbye!
```

## Learning Outcomes

By building this project, beginners learn to:
- Use **dictionaries** for data storage and retrieval.
- Implement **while loops** for continuous program execution.
- Create modular code using **functions**.
- Perform robust **input validation** and **error handling** (`try-except`).
- **Format strings** for clean console output.
- Perform **file I/O operations** (writing to `.txt` and `.csv` files).
