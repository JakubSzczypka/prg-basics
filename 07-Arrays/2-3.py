###
# Monthly expenses divided into categories and weeks
#
monthly_expenses = [
    [200, 50, 100],  # Week 1
    [180, 60, 110],  # Week 2
    [220, 55, 105],  # Week 3
    [210, 65, 95]    # Week 4
]

food_total = 0
transport_total = 0
utilities_total = 0
week_totals = []

for week in monthly_expenses:
    food_total += week[0]
    transport_total += week[1]
    utilities_total += week[2]
    week_totals.append(sum(week))

total_expenses = sum(week_totals)

print('MONTHLY EXPENSES')
print('----------------')
print('Food:', food_total)
print('Transport:', transport_total)
print('Utilities:', utilities_total)
for i, w_total in enumerate(week_totals, start=1):
    print(f'Week {i}:', w_total)
print('---------------')
print('TOTAL:', total_expenses)
