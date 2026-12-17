import random
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.prompt import Prompt, IntPrompt
from rich.text import Text
from rich import box

console = Console()

TOWNS = ["Kashgar", "Tash Rabat", "Naryn", "Osh", "Samarkand"]

BASE_PRICES = {
    "Kashgar": {"silk": 40, "tea": 15, "spices": 60, "felt": 35},
    "Tash Rabat": {"silk": 55, "tea": 20, "spices": 70, "felt": 25},
    "Naryn": {"silk": 65, "tea": 25, "spices": 80, "felt": 15},
    "Osh": {"silk": 75, "tea": 30, "spices": 65, "felt": 30},
    "Samarkand": {"silk": 90, "tea": 35, "spices": 50, "felt": 45},
}

ITEM_COLORS = {
    "silk": "[magenta]Silk[/magenta]",
    "tea": "[green]Tea[/green]",
    "spices": "[red]Spices[/red]",
    "felt": "[yellow]Felt[/yellow]",
}

MAX_DAYS = 30
CARGO_LIMIT = 20
START_COINS = 500
SCORE_FILE = "high_scores.txt"

ACHIEVEMENTS = {
    "first_steps": ("First Steps", "Start your journey as a merchant"),
    "window_shopper": ("Window Shopper", "Open the market"),
    "curious_trader": ("Curious Trader", "Try every option in the menu (1 to 4)"),
    "oops": ("Oops!", "Type a choice that is not in the menu"),
    "first_purchase": ("First Purchase", "Buy something at a market"),
    "first_profit": ("First Profit", "Sell goods and have more than you started with"),
    "full_cart": ("Full Cart", "Fill your horse with 20 items"),
    "explorer": ("Explorer", "Visit every town on the route"),
    "road_tested": ("Road Tested", "Survive your first event on the road"),
    "good_samaritan": ("Good Samaritan", "Help a lost traveller"),
    "rich_merchant": ("Rich Merchant", "Finish with a fortune of 1000 coins or more"),
    "survivor": ("Survivor", "Finish all 30 days of the journey"),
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
    used = sum(player["cargo"].values())

    cargo_display = " | ".join(
        f"{ITEM_COLORS[item]}: [bold white]{amount}[/bold white]"
        for item, amount in player["cargo"].items()
    )

    status_text = (
        f"📅 [bold cyan]Day:[/bold cyan] {player['day']}/{MAX_DAYS}   "
        f"📍 [bold green]Town:[/bold green] {player['town']}   "
        f"🪙 [bold gold1]Coins:[/bold gold1] {player['coins']}   "
        f"🐎 [bold cyan]Cargo:[/bold cyan] {used}/{CARGO_LIMIT}\n\n"
        f"📦 [bold]Current Inventory:[/bold] {cargo_display}"
    )

    console.print(
        Panel(status_text, title=f"👤 [bold yellow]{player['name']}'s Caravan[/bold yellow]", border_style="cyan",
              box=box.ROUNDED))


def unlock(player, key):
    if key not in player["achievements"]:
        player["achievements"].append(key)
        title, description = ACHIEVEMENTS[key]
        console.print(
            Panel(
                f"🌟 [bold yellow]{title}[/bold yellow] - [italic white]{description}[/italic white]",
                title="[bold green]🏆 ACHIEVEMENT UNLOCKED![/bold green]",
                border_style="yellow",
                box=box.DOUBLE
            )
        )


def check_menu_achievements(player, choice):
    if choice not in player["tried"]:
        player["tried"].append(choice)
    if len(player["tried"]) == 4:
        unlock(player, "curious_trader")


def show_achievements(player):
    table = Table(title="🏆 Achievements", box=box.ROUNDED, header_style="bold cyan")
    table.add_column("Status", justify="center", style="bold")
    table.add_column("Title", style="bold yellow")
    table.add_column("Description", style="white")

    for key, (title, description) in ACHIEVEMENTS.items():
        if key in player["achievements"]:
            table.add_row("[green]✅ Unlocked[/green]", title, description)
        else:
            table.add_row("[dim]🔒 Locked[/dim]", f"[dim]{title}[/dim]", f"[dim]{description}[/dim]")

    console.print(table)
    console.print(f"[bold cyan]Progress:[/bold cyan] {len(player['achievements'])}/{len(ACHIEVEMENTS)} completed\n")


def make_prices(town):
    prices = {}
    for item, base in BASE_PRICES[town].items():
        change = random.uniform(0.8, 1.2)
        prices[item] = round(base * change)
    return prices


def show_market(town, prices, player):
    table = Table(title=f"🏪 Market in {town}", box=box.ROUNDED, header_style="bold magenta")
    table.add_column("Good", style="bold")
    table.add_column("Price per Unit", justify="right", style="gold1")
    table.add_column("In Your Cargo", justify="right", style="cyan")

    for item, price in prices.items():
        colored_item = ITEM_COLORS.get(item, item.capitalize())
        in_cargo = str(player["cargo"][item])
        table.add_row(colored_item, f"{price} 🪙", in_cargo)

    console.print(table)


def ask_number(message):
    while True:
        try:
            number = IntPrompt.ask(f"[bold white]{message}[/bold white]")
            if number < 0:
                console.print("[red]❌ Please enter 0 or more.[/red]")
            else:
                return number
        except ValueError:
            console.print("[red]❌ That is not a valid number.[/red]")


def buy(player, prices):
    item = Prompt.ask("[bold cyan]What do you want to buy?[/bold cyan]").strip().lower()
    if item not in prices:
        console.print("[bold red]❌ This market does not sell that item.[/bold red]")
        return
    amount = ask_number(f"How many {item}?")
    if amount == 0:
        console.print("[yellow]You bought nothing.[/yellow]")
        return
    cost = amount * prices[item]
    space_left = CARGO_LIMIT - sum(player["cargo"].values())

    if cost > player["coins"]:
        console.print("[bold red]❌ You do not have enough coins![/bold red]")
    elif amount > space_left:
        console.print(f"[bold red]❌ Your horse can only carry {space_left} more items.[/bold red]")
    else:
        player["coins"] -= cost
        player["cargo"][item] += amount
        console.print(f"[bold green]✔ Bought {amount} {item} for {cost} coins.[/bold green]")
        unlock(player, "first_purchase")
        if sum(player["cargo"].values()) == CARGO_LIMIT:
            unlock(player, "full_cart")


def sell(player, prices):
    item = Prompt.ask("[bold cyan]What do you want to sell?[/bold cyan]").strip().lower()
    if item not in prices:
        console.print("[bold red]❌ This market does not buy that.[/bold red]")
        return
    have = player["cargo"][item]
    if have == 0:
        console.print(f"[bold red]❌ You have no {item} to sell.[/bold red]")
        return
    amount = ask_number(f"How many {item}?")
    if amount == 0:
        console.print("[yellow]You sold nothing.[/yellow]")
        return
    if amount > have:
        console.print(f"[bold red]❌ You only have {have} {item}.[/bold red]")
        return
    income = amount * prices[item]
    player["coins"] += income
    player["cargo"][item] -= amount
    console.print(f"[bold green]✔ Sold {amount} {item} for {income} coins![/bold green]")
    if player["coins"] > START_COINS:
        unlock(player, "first_profit")


def pick_cargo_item(player):
    carried = [item for item, amount in player["cargo"].items() if amount > 0]
    return random.choice(carried) if carried else None


def road_event(player):
    chance = random.random()
    happened = True

    if chance < 0.12:
        lost = player["coins"] // 5
        player["coins"] -= lost
        console.print(
            Panel(f"[bold red]⚔️ BANDITS![/bold red] They ambushed you and took [bold gold1]{lost} coins[/bold gold1].",
                  border_style="red"))
    elif chance < 0.20:
        player["day"] += 1
        console.print(Panel(
            "[bold blue]❄️ MOUNTAIN STORM![/bold blue] The pass is blocked. You lose [bold cyan]1 extra day[/bold cyan].",
            border_style="blue"))
    elif chance < 0.27:
        gift = random.randint(20, 60)
        player["coins"] += gift
        console.print(Panel(
            f"[bold green]🤝 LOST TRAVELLER![/bold green] You helped a lost nomad. He rewarded you with [bold gold1]{gift} coins[/bold gold1].",
            border_style="green"))
        unlock(player, "good_samaritan")
    elif chance < 0.33:
        item = pick_cargo_item(player)
        if item is None:
            console.print(Panel(
                "[italic cyan]🐆 A snow leopard watches from the rocks, but you have no cargo to lose.[/italic cyan]",
                border_style="cyan"))
        else:
            lost = min(random.randint(1, 3), player["cargo"][item])
            player["cargo"][item] -= lost
            console.print(Panel(
                f"[bold red]🐆 SNOW LEOPARD![/bold red] It spooked your horse! You dropped [bold yellow]{lost} {item}[/bold yellow] into the ravine.",
                border_style="red"))
    elif chance < 0.39:
        space_left = CARGO_LIMIT - sum(player["cargo"].values())
        if space_left == 0:
            console.print(
                Panel("[italic yellow]⛺ You find an abandoned caravan, but your cart is already full.[/italic yellow]",
                      border_style="yellow"))
        else:
            item = random.choice(list(player["cargo"].keys()))
            found = min(random.randint(1, 3), space_left)
            player["cargo"][item] += found
            console.print(Panel(
                f"[bold green]⛺ ABANDONED CARAVAN![/bold green] You scavenge [bold yellow]{found} {item}[/bold yellow] for free!",
                border_style="green"))
    elif chance < 0.45:
        tax = player["coins"] // 20
        player["coins"] -= tax
        console.print(Panel(
            f"[bold yellow]🛡️ BORDER GUARD![/bold yellow] A garrison checks your papers. You pay [bold gold1]{tax} coins[/bold gold1] in tax.",
            border_style="yellow"))
    else:
        happened = False

    if happened:
        unlock(player, "road_tested")


def travel(player):
    table = Table(title="🗺️ Travel Destination", box=box.ROUNDED)
    table.add_column("No.", justify="center", style="bold cyan")
    table.add_column("Town", style="bold white")
    table.add_column("Distance (Days)", justify="right", style="cyan")

    for number, town in enumerate(TOWNS, start=1):
        if town == player["town"]:
            table.add_row(str(number), f"[bold green]{town}[/bold green]", "[green](You are here)[/green]")
        else:
            days = abs(TOWNS.index(town) - TOWNS.index(player["town"]))
            table.add_row(str(number), town, f"{days} day(s)")

    console.print(table)

    number = ask_number("Choose Town Number: ")
    if number < 1 or number > len(TOWNS):
        console.print(f"[bold red]❌ Please choose between 1 and {len(TOWNS)}.[/bold red]")
        return False

    destination = TOWNS[number - 1]
    if destination == player["town"]:
        console.print("[yellow]You are already in this town![/yellow]")
        return False

    days = abs(TOWNS.index(destination) - TOWNS.index(player["town"]))
    player["day"] += days
    player["town"] = destination
    console.print(f"\n[bold cyan]🐎 Travelling to {destination}... Arrival in {days} day(s).[/bold cyan]\n")

    if destination not in player["visited"]:
        player["visited"].append(destination)
    if len(player["visited"]) == len(TOWNS):
        unlock(player, "explorer")

    road_event(player)
    return True


def final_score(player, prices):
    total = player["coins"]
    for item, amount in player["cargo"].items():
        total += amount * prices[item]
    return total


def save_score(name, score):
    name = name.replace(",", " ")
    with open(SCORE_FILE, "a") as file:
        file.write(f"{name},{score}\n")


def show_high_scores():
    scores = []
    try:
        with open(SCORE_FILE) as file:
            for line in file:
                try:
                    name, score = line.strip().split(",")
                    scores.append((int(score), name))
                except ValueError:
                    pass
    except FileNotFoundError:
        console.print("[yellow]No high scores yet.[/yellow]")
        return

    scores.sort(reverse=True)
    table = Table(title="🏆 Top 5 Merchants", box=box.ROUNDED, header_style="bold gold1")
    table.add_column("Rank", justify="center", style="bold")
    table.add_column("Merchant Name", style="white")
    table.add_column("Final Fortune", justify="right", style="bold gold1")

    for rank, (score, name) in enumerate(scores[:5], start=1):
        medal = "🥇" if rank == 1 else "🥈" if rank == 2 else "🥉" if rank == 3 else f"#{rank}"
        table.add_row(medal, name, f"{score} 🪙")

    console.print(table)


def main():
    console.print(
        Panel.fit(
            "[bold gold1]🐫 SILK ROAD TRADER 🐫[/bold gold1]\n"
            "[italic cyan]Kashgar • Tash Rabat • Naryn • Osh • Samarkand[/italic cyan]",
            border_style="yellow",
            box=box.DOUBLE
        )
    )

    name = Prompt.ask("[bold white]What is your name, merchant?[/bold white]").strip()
    if name == "":
        name = "Merchant"

    player = new_player(name)
    console.print(
        f"\n[bold green]Welcome, {name}![/bold green] You begin your journey in [bold cyan]Naryn[/bold cyan] with [bold gold1]{player['coins']} coins[/bold gold1].")
    console.print(f"You have [bold red]{MAX_DAYS} days[/bold red]. Buy low, sell high, and watch out for the road!\n")
    unlock(player, "first_steps")

    prices = make_prices(player["town"])

    while player["day"] <= MAX_DAYS:
        show_status(player)
        console.print(
            "[bold cyan]1.[/bold cyan] Market  [bold cyan]2.[/bold cyan] Buy  [bold cyan]3.[/bold cyan] Sell  [bold cyan]4.[/bold cyan] Travel  [bold cyan]5.[/bold cyan] Quit")
        choice = Prompt.ask("[bold green]Choose an action[/bold green]").strip()

        if choice in ["1", "2", "3", "4"]:
            check_menu_achievements(player, choice)

        if choice == "1":
            show_market(player["town"], prices, player)
            unlock(player, "window_shopper")
        elif choice == "2":
            show_market(player["town"], prices, player)
            buy(player, prices)
        elif choice == "3":
            show_market(player["town"], prices, player)
            sell(player, prices)
        elif choice == "4":
            if travel(player):
                prices = make_prices(player["town"])
        elif choice == "5":
            break
        else:
            console.print("[bold red]❌ Invalid choice! Please pick 1 to 5.[/bold red]")
            unlock(player, "oops")

    finished_all_days = player["day"] > MAX_DAYS
    score = final_score(player, prices)

    console.print(
        Panel(
            f"💰 [bold white]Final Fortune:[/bold white] [bold gold1]{score} coins[/bold gold1]",
            title="[bold yellow]🎉 THE JOURNEY ENDS 🎉[/bold yellow]",
            border_style="green",
            box=box.HEAVY
        )
    )

    if finished_all_days:
        unlock(player, "survivor")
    if score >= 1000:
        unlock(player, "rich_merchant")

    save_score(name, score)
    show_high_scores()
    show_achievements(player)


if __name__ == "__main__":
    main()