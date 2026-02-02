def main ():
    amount_due = 50
    coins = [5,10,25]
    while amount_due > 0 :
        print(f"Amount Due: {amount_due}")
        coin = int(input(" insert Coin : "))
        if coin in coins :
            amount_due -= coin

    change =abs(amount_due)
    print(f"Change Owed: {change}")

main ()
