arr=[7,1,5,3,6,4]

min_price=float('inf')
max_profit=0

for i in arr:
    if i <min_price:
        min_price=i
    current_profit=i-min_price
    max_profit=max(current_profit,max_profit)
print(max_profit)

#Dynamically find the min_price and update the profit dynamically.