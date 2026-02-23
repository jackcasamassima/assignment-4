# salary_adjustment.py
# Employee Salary Adjustment Simulator


# Helper function for input validation
def get_valid_float(prompt):
    """
    Prompts user for a float and keeps asking until valid input is entered.
    Returns a valid float.
    """
    
    while True:
        try:
            value = float(input(prompt).strip())
            return value
        
        except ValueError:
            print("Invalid input. Please enter a numeric value.")


# Main program function
def main():
    print("Employee Salary Adjustment Simulator")
    
    # Get current salary
    current_salary = get_valid_float("Enter employee's current salary: ")
    
    # Get adjustment percentage with custom validation
    while True:
        try:
            adjustment_percent = get_valid_float(
                "Enter adjustment percentage (0–100): "
            )
            
            # Custom check for negative percentage
            if adjustment_percent < 0:
                raise ValueError("Adjustment percentage cannot be negative.")
            
            # Optional: ensure percentage not above 100
            if adjustment_percent > 100:
                raise ValueError("Adjustment percentage cannot exceed 100.")
            
            break  # valid percentage → exit loop
        
        except ValueError as error:
            print(error)
    
    # Calculate new salary
    adjustment_amount = current_salary * (adjustment_percent / 100)
    new_salary = current_salary + adjustment_amount
    
    # Print result
    print(f"\nNew Salary: ${new_salary:.2f}")


# Run program
main()