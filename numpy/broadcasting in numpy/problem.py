prices=[100,200,550,230,450]

discount=10
final_price=[]

for price in prices:
    ali=price-(price*10/100)
    final_price.append(ali)
print(final_price)
    