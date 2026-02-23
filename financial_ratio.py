# financial_ratio.py
# Program to calculate a business profit margin ratio (profit / revenue)


print("Financial Ratio Calculator (Profit Margin)")

while True:  # infinite loop to keep prompting until valid inputs
    
    try:
        # Get user input
        profit = float(input("Enter profit amount: ").strip())
        revenue = float(input("Enter revenue amount: ").strip())
        
        # Calculate profit margin
        ratio = profit / revenue

    except ValueError:
        # Silent reprompt for invalid numeric input
        pass
    
    except ZeroDivisionError:
        # Silent reprompt if revenue is zero
        pass
    
    else:
        # Runs only if NO exceptions occur
        percentage = ratio * 100
        print(f"\nProfit Margin: {percentage:.2f}%")
        break  # exit loop after successful calculation
    