# sales_data.py
# Program to collect valid sales data and calculate total revenue

# Function to get a valid number from the user
def get_valid_number(prompt, number_type):
    """
    Prompts user for input and keeps asking until a valid number is entered.
    
    Parameters:
    prompt (str): message shown to user
    number_type (type): int or float
    
    Returns:
    int or float: validated number
    """
    
    while True:
        user_input = input(prompt).strip()
        
        try:
            # Convert input to desired type
            value = number_type(user_input)
            
            # Prevent negative values (optional but good practice)
            if value < 0:
                print("Please enter a non-negative number.")
            else:
                return value
        
        except ValueError:
            print("Invalid input. Please enter a valid number.")


# Main program
print("Retail Sales Data Entry")

# Get valid inputs
units_sold = get_valid_number("Enter number of units sold: ", int)
price_per_unit = get_valid_number("Enter price per unit: ", float)

# Calculate revenue
total_revenue = units_sold * price_per_unit

# Display result
print(f"\nTotal Revenue: ${total_revenue:.2f}")