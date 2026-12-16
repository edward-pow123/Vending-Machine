import pprint 


#initilizing variables
items_bought = []
cost = 0.0
paid = 0.0
payment_complete = False
choice = None
complete = False


#defining cost and allowed coins
ITEM_COST = {
    "Crisps(1)": 0.5,
    "Crisps(2)": 0.5,
    "Chocolate(1)": 0.75,
    "Chocolate(2)": 0.8,
    "Sweets(1)": 0.4,
    "Sweets(2)": 0.6,
    "Sandwich(1)": 1.2,
    "Sandwich(2)": 1.4,
    "Drink(1)": 0.95,
    "Drink(2)": 1.5,
}

ALLOWED_COINS = {
    "1p": 0.01,
    "2p": 0.02,
    "5p": 0.05,
    "10p": 0.1,
    "20p": 0.2,
    "50p": 0.5,
    "£1": 1.0,
    "£2": 2.0
}

#prints a list of items with cost
print_cost=input("Do you want to see the cost of items y/n \n")
if print_cost == "y":
    pprint.pprint(ITEM_COST)
    print("")

#enters number of items


while complete == False:
#asks user for items and works out cost then ouputs cost

    try:
        num_of_items=int(input("How many items would you like: "))
        print()
        for i in range(num_of_items):
            complete = False
            while complete == False:
                item=input("Enter an item: ")                 
                try:
                    cost = cost + ITEM_COST[item]
                    items_bought.append(item)
                    complete = True 
                except:
                    print("invalid item try again")
    
    except:
        print("please enter a number")


complete = False


print("Your price is: " + str(cost) +"\n")


#inputing money and adding it to paid
while payment_complete == False:

    print("These are the allowed coins:")
    pprint.pprint(ALLOWED_COINS)
    print("\nEnter coin, enter '.' to stop\n")
    print("\nEnter '!' to cancel payment\n")

    while True:
        choice=input("")
        if choice in ALLOWED_COINS.keys():
            paid += ALLOWED_COINS[choice]
        
        elif choice == "!" or choice == ".":
            break
        
        elif choice not in ALLOWED_COINS.keys() and choice != ".":
            print("")
            print("Coin not allowed please enter the name of the coin in this format:")
            print("")
            pprint.pprint(ALLOWED_COINS)

    if choice == "!":
        break
    
    elif cost == paid:
        print("PAYMENT COMPLETE NO CHANGE")
        payment_complete = True
        

    elif paid > cost:
        print(f"PAYMENT COMPLETE YOUR CHANGE IS : £{round(paid-cost, 2)}")
        payment_complete = True
        

    else:
        print(f"INSUFFICIENT FUNDS RETURNING: £{round(paid, 2)}")
        paid=0.0

if payment_complete == True:
    print("\nHERE ARE YOUR ITEMS: \n")
    print(items_bought)
    
    with open("bought.txt", "a") as f:
        f.write(f"Items bought:{items_bought} Price: {cost}\n")