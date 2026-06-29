#Kedence algorithm
#leetcode 121

price=[7,1,5,3,6,4]
current_sum=0
max_profit=0

for i in range(1,len(price)):
    differ=price[i]-price[i-1]

    current_sum=max((0,current_sum+differ))
    max_profit=max(max_profit,current_sum)

print(max_profit)