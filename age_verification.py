# age_verification.py
# Program to verify customer age for marketing campaign eligibility


# Function to get a valid customer age
def get_customer_age():
    """
    Prompts user for customer's age until a valid positive integer is entered.
    
    Returns:
    int: validated age
    """
    
    while True:  # infinite loop
        user_input = input("Enter customer's age: ").strip()
        
        try:
            age = int(user_input)
            
            if age <= 0:
                print("Please enter a positive age.")
            else:
                return age
        
        except ValueError:
            print("Invalid input. Please enter a whole number.")


# Main program
print("Customer Age Verification System")

# --- Simulating NameError handling ---
# Uncomment the next line to fix the NameError after testing
# customer_age = 0

try:
    # This will cause a NameError if customer_age is not defined
    print(f"Previous customer age record: {customer_age}")

except NameError:
    print("Customer age variable not found. Collecting new data...")
    customer_age = get_customer_age()


# Check eligibility for age-restricted promotion
if customer_age >= 18:
    print("\nCustomer is eligible for age-restricted promotions.")
else:
    print("\nCustomer is NOT eligible for age-restricted promotions.")