# inventory_checker.py
# Program to check inventory levels and alert for reorder if needed

# Function to get a valid integer from user
def get_valid_integer(prompt):
    """
    Prompts user for an integer and keeps asking until valid input is entered.
    
    Parameters:
    prompt (str): message shown to user
    
    Returns:
    int: validated integer
    """
    
    while True:  # infinite loop
        user_input = input(prompt).strip()
        
        try:
            value = int(user_input)
            return value
        
        except ValueError:
            print("Invalid input. Please enter a whole number.")


# Main program
print("Inventory Quantity Checker")

# Get valid inputs
inventory = get_valid_integer("Enter current inventory level: ")
threshold = get_valid_integer("Enter minimum reorder threshold: ")

# Check inventory status
if inventory < threshold:
    print("\n⚠️ Reorder Alert: Inventory is below the minimum threshold.")
else:
    print("\nInventory level is sufficient.")

# Calculate inventory percentage relative to threshold
# Demonstrates ZeroDivisionError handling
try:
    percentage = (inventory / threshold) * 100
    print(f"Inventory is {percentage:.2f}% of the threshold level.")
    
except ZeroDivisionError:
    print("Cannot calculate percentage because threshold cannot be zero.")