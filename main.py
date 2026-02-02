import art
print(art.logo)

bidders = {}
keep_placing_bids = True

while keep_placing_bids:
    # TODO-1: Ask the user for input
    name = input("What is your name? ")
    bid = int(input("What is your bid? $"))

    # TODO-2: Save data into dictionary {name: price}
    bidders[name] = bid

    # TODO-3: Whether if new bids need to be added
    new_bidders = input("Are there any other bidders? Type 'yes' or 'no'\n").lower()
    if new_bidders == "no":
        keep_placing_bids = False
    else:
        print("\n" * 20)

# TODO-4: Compare bids in dictionary
highest_bidder = max(bidders, key=bidders.get)
print("\n" * 20)
print(f"The winner is {highest_bidder} with a bid of ${bidders[highest_bidder]}.")
