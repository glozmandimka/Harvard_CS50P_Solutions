coke_price = 50
while coke_price > 0:
    print(f"Amount Due: {coke_price}")
    coin = int(input("Insert Coin: "))
    if coin not in [5, 10, 25]:
        continue
    coke_price -= coin
print(f"Change Owed: {abs(coke_price)}")
