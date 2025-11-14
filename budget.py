# Daily Budget Checker

# Get the user's daily budget
budget = float(input("Enter your daily budget: "))

# Get how much they spent today
spent = float(input("Enter how much you spent today: "))

# Calculate remaining money or amount over budget
difference = budget - spent

# Boolean to check if spending is within budget
within_budget = spent <= budget

print("\n--- Budget Summary ---")

if within_budget:
    print("You stayed within your budget today.")
    print("Money left over:", difference)
else:
    print("You went over your budget today.")
    print("Amount overspent:", abs(difference))
