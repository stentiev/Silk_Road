import random

TOWNS = ["Kashgar", "Tash Rabat", "Naryn", "Osh", "Samarkand"]

BASE_PRICES = {
    "Kashgar": {"silk": 40, "tea": 15, "spices": 60, "felt": 35},
    "Tash Rabat": {"silk": 55, "tea": 20, "spices": 70, "felt": 25},
    "Naryn": {"silk": 65, "tea": 25, "spices": 80, "felt": 15},
    "Osh": {"silk": 75, "tea": 30, "spices": 65, "felt": 30},
    "Samarkand": {"silk": 90, "tea": 35, "spices": 50, "felt": 45},
}

MAX_DAYS = 30
CARGO_LIMIT = 20
START_COINS = 500

ACHIEVEMENTS = {
    "first_steps": ("First Steps", "Start your journey as a merchant"),
    "window_shopper": ("Window Shopper", "Open the market"),
    "curious_trader": ("Curious Trader", "Try every option in the menu (1 to 4)"),
    "oops": ("Oops!", "Type a choice that is not in the menu"),
    "first_purchase": ("First Purchase", "Buy something at a market"),
    "first_profit": ("First Profit", "Sell goods and have more than you started with"),
    "full_cart": ("Full Cart", "Fill your horse with 20 items"),
    "explorer": ("Explorer", "Visit every town on the route"),
}


def new_player(name):
    return {
        "name": name,
        "coins": START_COINS,
        "day": 1,
        "town": "Naryn",
        "cargo": {"silk": 0, "tea": 0, "spices": 0, "felt": 0},
        "achievements": [],
        "tried": [],
        "visited": ["Naryn"],
    }


def show_status(player):
    print(f"\n--- Day {player['day']} of {MAX_DAYS} | {player['town']} ---")
    print(f"Coins: {player['coins']}")
    used = sum(player["cargo"].values())
    print(f"Cargo ({used}/{CARGO_LIMIT}):", end=" ")
    for item, amount in player["cargo"].items():
        print(f"{item}={amount}", end=" ")
    print()

def unlock(player, key):
    if key not in player["achievements"]:
        player["achievements"].append(key)
        title, description = ACHIEVEMENTS[key]
        print(f"*** Achievement unlocked: {title} - {description} ***")


def check_menu_achievements(player, choice):
    if choice not in player["tried"]:
        player["tried"].append(choice)
    if len(player["tried"]) == 4:
        unlock(player, "curious_trader")


def show_achievements(player):
    print("\n=== Achievements ===")
    for key, (title, description) in ACHIEVEMENTS.items():
        mark = "x" if key in player["achievements"] else " "
        print(f"[{mark}] {title:<16} {description}")
    print(f"Unlocked: {len(player['achievements'])}/{len(ACHIEVEMENTS)}")

def make_prices(town):
    prices = {}
    for item, base in BASE_PRICES[town].items():
        change = random.uniform(0.8, 1.2)
        prices[item] = round(base * change)
    return prices


def show_market(town, prices):
    print(f"\nMarket in {town}:")
    for item, price in prices.items():
        print(f"  {item:<8} {price:>4} coins")



def ask_number(message):
    while True:
        try:
            number = int(input(message))
            if number < 0:
                print("Please enter 0 or more.")
            else:
                return number
        except ValueError:
            print("That is not a number. Try again.")


def buy(player, prices):
    item = input("What do you want to buy? ").strip().lower()
    if item not in prices:
        print("This market does not sell that.")
        return
    amount = ask_number(f"How many {item}? ")
    if amount == 0:
        print("You buy nothing.")
        return
    cost = amount * prices[item]
    space_left = CARGO_LIMIT - sum(player["cargo"].values())
    if cost > player["coins"]:
        print("You do not have enough coins.")
    elif amount > space_left:
        print(f"Your horse can only carry {space_left} more.")
    else:
        player["coins"] -= cost
        player["cargo"][item] += amount
        print(f"You bought {amount} {item} for {cost} coins.")
        unlock(player, "first_purchase")
        if sum(player["cargo"].values()) == CARGO_LIMIT:
            unlock(player, "full_cart")


def sell(player, prices):
    item = input("What do you want to sell? ").strip().lower()
    if item not in prices:
        print("This market does not buy that.")
        return
    have = player["cargo"][item]
    if have == 0:
        print(f"You have no {item} to sell.")
        return
    amount = ask_number(f"How many {item}? ")
    if amount == 0:
        print("You sell nothing.")
        return
    if amount > have:
        print(f"You only have {have} {item}.")
        return
    income = amount * prices[item]
    player["coins"] += income
    player["cargo"][item] -= amount
    print(f"You sold {amount} {item} for {income} coins.")
    if player["coins"] > START_COINS:
        unlock(player, "first_profit")


def travel(player):
    print("\nWhere do you want to go?")
    for number, town in enumerate(TOWNS, start=1):
        marker = "  (you are here)" if town == player["town"] else ""
        print(f"  {number}. {town}{marker}")

    number = ask_number("Town number: ")
    if number < 1 or number > len(TOWNS):
        print(f"Please choose a number from 1 to {len(TOWNS)}.")
        return False

    destination = TOWNS[number - 1]
    if destination == player["town"]:
        print("You are already there!")
        return False

    days = abs(TOWNS.index(destination) - TOWNS.index(player["town"]))
    player["day"] += days
    player["town"] = destination
    print(f"You travel to {destination}. The journey takes {days} day(s).")

    if destination not in player["visited"]:
        player["visited"].append(destination)
    if len(player["visited"]) == len(TOWNS):
        unlock(player, "explorer")
    return True


def main():
    print("=" * 40)
    print("        SILK ROAD TRADER")
    print("   Kashgar - Naryn - Samarkand")
    print("=" * 40)

    name = input("What is your name, merchant? ").strip()
    if name == "":
        name = "Merchant"

    player = new_player(name)
    print(f"Welcome, {name}! You start in Naryn with {player['coins']} coins.")
    unlock(player, "first_steps")

    prices = make_prices(player["town"])

    while player["day"] <= MAX_DAYS:
        show_status(player)
        print("1. Market 2. Buy 3. Sell 4. Travel 5. Quit")
        choice = input("> ").strip()

        if choice in ["1", "2", "3", "4"]:
            check_menu_achievements(player, choice)

        if choice == "1":
            show_market(player["town"], prices)
            unlock(player, "window_shopper")
        elif choice == "2":
            show_market(player["town"], prices)
            buy(player, prices)
        elif choice == "3":
            show_market(player["town"], prices)
            sell(player, prices)
        elif choice == "4":
            if travel(player):
                prices = make_prices(player["town"])
        elif choice == "5":
            break
        else:
            print("Please choose 1 to 5.")
            unlock(player, "oops")

    print("\nThe journey is over!")
    print(f"You finish with {player['coins']} coins.")
    show_achievements(player)


if __name__ == "__main__":
    main()
