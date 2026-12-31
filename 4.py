import numpy as np
branch1 = list(map(int, input("Enter 3 days sales for Branch 1: ").split()))
branch2 = list(map(int, input("Enter 3 days sales for Branch 2: ").split()))
sales = np.array([branch1, branch2])
bonus = int(input("Enter festival bonus amount: "))
sales = sales + bonus
branch_total = np.sum(sales, axis=1)
daily_average = np.mean(sales, axis=0)
high_sales = sales[sales > 1500]
branch1_selected = sales[0, [0, 2]]
print("Sales with Bonus:\n",sales)
print("Total Sales per Branch:", branch_total)
print("Average Daily Sales:", daily_average)
print("High Sales (>1500):", high_sales)
print("Branch 1 (Day 1 & Day 3):", branch1_selected)
