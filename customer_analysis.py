# This is a simple data analysis on my phone!
# We'll create a small dataset and analyze it

# A list of daily customers for a week
customers_per_day = [50, 45, 60, 55, 70, 80, 65]

# Calculate the total weekly customers
total_customers = sum(customers_per_day)
print("Total customers this week:", total_customers)

# Calculate the average daily customers
average_customers = total_customers / len(customers_per_day)
print("Average daily customers:", round(average_customers, 2))

# Find the busiest day
busiest_day = max(customers_per_day)
print("Busiest day had", busiest_day, "customers.")

# Let's see which day was above average
print("\nDays above average:")
for i, customers in enumerate(customers_per_day):
    if customers > average_customers:
        day_name = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"][i]
        print(f"- {day_name}: {customers} customers")
