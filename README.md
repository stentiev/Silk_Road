# Silk Road Trader

**Bonus challenge:** Achievements

## 1. What Is This Project?

Silk Road Trader is a small text game that runs in the terminal.

You play as a merchant who travels along the ancient Silk Road. You buy goods in towns where they are cheap and sell them in towns where they are expensive.

You have 30 days to travel and trade. At the end of the game, your final score is calculated from your coins and the value of your cargo. The score is saved to a file, and the Top 5 merchants are shown.

The route has five towns, in this order:

`Kashgar → Tash Rabat → Naryn → Osh → Samarkand`

**Goods:** silk, tea, spices, and felt.

**Dangers:** bandits, mountain storms, and other road events. See [Section 5](#5-how-the-code-works) for details.

## 2. How to Run the Game

**Requirement:** Python 3. No extra libraries are needed.

1. Put `silk_road.py` in a folder.
2. Open a terminal in that folder.
3. Run the game with:

   ```bash
   python silk_road.py
   ```

   On some computers, use:

   ```bash
   python3 silk_road.py
   ```

The file `high_scores.txt` is created automatically after the first game.

## 3. How to Play

You start in Naryn with 500 coins.

Your horse can carry up to 20 items in total.

Each turn, the game shows the day, your town, your coins, and your cargo. Then you choose an option from the menu:

1. **Market** — Show the prices in the current town.
2. **Buy** — Enter the item name and the quantity you want to buy.
3. **Sell** — Enter the item name and the quantity you want to sell.
4. **Travel** — Choose a town from the list.
5. **Quit** — End the game. Your score still counts.

Travelling one town along the route costs one day. Travelling from Kashgar to Samarkand costs four days.

Prices can change by up to 20% whenever you arrive in a town.

A road event may happen after each trip.

The game ends after day 30 or when you choose **Quit**.

### Example

```text
What is your name, merchant? Aibek
Welcome, Aibek! You start in Naryn with 500 coins.

--- Day 1 of 30 | Naryn ---
Coins: 500
Cargo (0/20): silk=0 tea=0 spices=0 felt=0
1. Market 2. Buy 3. Sell 4. Travel 5. Quit
> 2
What do you want to buy? felt
How many felt? 10
You bought 10 felt for 150 coins.
```

**Tip:** Felt is cheap in Naryn, at about 15 coins, and expensive in Samarkand, at about 45 coins. Silk is cheap in Kashgar, at about 40 coins, and expensive in Samarkand, at about 90 coins.

Find a good route and repeat it!

The game handles incorrect input without crashing. Letters, negative numbers, unknown items, attempts to carry too many items, and attempts to spend too much money produce a message, and the game asks again.

## 4. Python Concepts Used

| Concept | Where it is used |
|---|---|
| Variables and constants | Constants such as `MAX_DAYS`, `CARGO_LIMIT`, `START_COINS`, and `TOWNS`. |
| Input and output | `input()` for choices and `print()` with f-strings and formatting such as `{item:<8}` and `{price:>4}`. |
| `if` / `elif` / `else` | Menu choices and checks in `buy()`, `sell()`, and `travel()`. |
| Loops | `while` loops for the game and `ask_number()`; `for` loops for markets, cargo, and scores. |
| Lists | `TOWNS`, achievements, visited towns, and scores. |
| Dictionaries | `BASE_PRICES` stores town and item prices; the player dictionary stores the name, coins, day, town, and cargo. |
| Functions | Each part of the game is handled by its own function. |
| Exceptions | `try` / `except ValueError` in `ask_number()` and `show_high_scores()`; `FileNotFoundError` is handled when there is no score file yet. |
| `random` module | `random.uniform()` changes prices; `random.random()`, `randint()`, and `choice()` are used for road events. |
| Files | `high_scores.txt` is written to in append mode (`"a"`) and read line by line. |
| Other tools | `enumerate()`, `abs()`, `.index()`, `sum()`, `sort()`, tuples, `.strip()`, `.lower()`, and `.split()`. |

## 5. How the Code Works

### Game Data

- `TOWNS`, `BASE_PRICES`, `MAX_DAYS`, `CARGO_LIMIT`, `START_COINS`, and `ACHIEVEMENTS` store the game's settings and data.

### Player

- `new_player(name)` creates the player dictionary with starting values.
- `show_status(player)` displays the day, town, coins, and cargo.

### Market

- `make_prices(town)` generates prices that can be up to 20% above or below the town's base prices.
- `show_market(town, ...)` prints the price list in neat columns.

### Buying and Selling

- `ask_number(message)` keeps asking until the player enters a number greater than or equal to zero.
- `buy(player, prices)` checks the item, the player's coins, and the available cargo space. It then updates the coins and cargo.
- `sell(player, prices)` checks the item and the quantity owned. It then updates the coins and cargo.

### Travel and Events

- `travel(player)` shows the numbered town choices, checks the selection, counts travel days using the distance between towns, moves the player, and calls `road_event()`.
- `road_event(player)` chooses a random event on the road.
- `pick_cargo_item(player)` chooses a random item the player is carrying.

### Score

- `final_score(...)` calculates the final score from the player's coins and the value of their cargo.
- `save_score(name, score)` adds the player's name and score to `high_scores.txt`.
- `show_high_scores()` reads the score file and displays the Top 5 merchants.

### Main Game

- `main()` displays the welcome message, runs the game loop, and shows the final score.

### Road Events

Road events have a 45% chance of occurring after each trip.

Events from the task:

- **Bandits:** You lose one fifth of your coins.
- **Mountain storm:** You lose one extra day.
- **Lost traveller:** The traveller gives you 20–60 coins.

Additional events:

- **Snow leopard:** It scares your horse, and you drop 1–3 items.
- **Abandoned caravan:** You find 1–3 free items if you have enough cargo space.
- **Border guard:** You pay 5% of your coins as tax.

## 6. Bonus Challenge: Achievements

The game has 12 achievements.

When you unlock an achievement, the game prints a message. At the end, all achievements are shown. `[x]` means unlocked, and `[ ]` means locked.

- **First Steps** — Start your journey.
- **Window Shopper** — Open the market.
- **Curious Trader** — Try every menu option from 1 to 4.
- **Oops!** — Enter a choice that is not in the menu.
- **First Purchase** — Buy something.
- **First Profit** — Sell something and end up with more than 500 coins.
- **Full Cart** — Carry 20 items.
- **Explorer** — Visit all five towns.
- **Road Tested** — Survive your first road event.
- **Good Samaritan** — Help the lost traveller.
- **Rich Merchant** — Finish with 1,000 coins or more.
- **Survivor** — Play all 30 days without quitting early.

The `ACHIEVEMENTS` dictionary holds each achievement's title and description.

The player has a list of unlocked achievement keys. The `unlock(player, key)` function adds an achievement only once and prints a message when it is unlocked.

Other functions, including `buy()`, `sell()`, `travel()`, `road_event()`, and `main()`, call `unlock()` when the player meets an achievement's condition.

The `show_achievements()` function prints the final achievement list.