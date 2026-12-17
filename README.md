# Silk Road Trader

**Bonus challenge:** Achievements

## 1. What Is This Project?

Silk Road Trader is a text game that runs in the terminal, styled with the **Rich** library for colored text, borders, panels, and tables.

You play as a merchant who travels along the ancient Silk Road. You buy goods in towns where they are cheap and sell them in towns where they are expensive.

You have 30 days to travel and trade. At the end of the game, your final score is calculated from your coins and the value of your cargo using the current market prices. The score is saved to a file, and the Top 5 merchants are shown in a styled leaderboard.

The route has five towns, in this order:

`Kashgar → Tash Rabat → Naryn → Osh → Samarkand`

**Goods:** silk, tea, spices, and felt.

**Dangers:** bandits, mountain storms, and other road events. See [Section 5](#5-how-the-code-works) for details.

## 2. How to Run the Game

**Requirements:** Python 3 and the `rich` library.

1. Put `sil_road.py` in a folder.
2. Open a terminal in that folder.
3. Install the required `rich` library:

   ```bash
   pip install rich
   ```

4. Run the game with:

   ```bash
   python sil_road.py
   ```

   On some computers, use:

   ```bash
   python3 sil_road.py
   ```

The file `high_scores.txt` is created automatically when the first score is saved.

## 3. How to Play

You start in Naryn with 500 coins.

Your horse can carry up to 20 items in total.

Each turn, the game shows a styled status panel containing the day, your town, your coins, and your current cargo. Then you choose an option from the menu:

1. **Market** — Show the prices in the current town and your inventory.
2. **Buy** — Enter the item name and the quantity you want to buy.
3. **Sell** — Enter the item name and the quantity you want to sell.
4. **Travel** — Choose a town from the list.
5. **Quit** — End the game. Your score still counts.

Travelling costs days depending on the distance between towns. For example, travelling between neighboring towns costs one day, while travelling from Kashgar to Samarkand costs four days.

Prices can change by up to 20% whenever you successfully arrive in a new town.

A road event may happen after each trip.

The game ends after day 30 or when you choose **Quit**.

### Example

The game starts with a styled welcome banner, followed by the player's information and the first achievement notification.

```text
╔════════════════════════════════════════════════╗
║ 🐫 SILK ROAD TRADER 🐫                         ║
║ Kashgar • Tash Rabat • Naryn • Osh • Samarkand ║
╚════════════════════════════════════════════════╝

What is your name, merchant?: User

Welcome, User! You begin your journey in Naryn with 500 coins.
You have 30 days. Buy low, sell high, and watch out for the road!

╔═════════════════════════ 🏆 ACHIEVEMENT UNLOCKED! ══════════════════════════╗
║ 🌟 First Steps - Start your journey as a merchant                           ║
╚═════════════════════════════════════════════════════════════════════════════╝

┌───────────────────────────── 👤 User's Caravan ─────────────────────────────┐
│ 📅 Day: 1/30   📍 Town: Naryn   🪙 Coins: 500   🐎 Cargo: 0/20              │
│                                                                             │
│ 📦 Current Inventory: Silk: 0 | Tea: 0 | Spices: 0 | Felt: 0                │
└─────────────────────────────────────────────────────────────────────────────┘

1. Market  2. Buy  3. Sell  4. Travel  5. Quit

Choose an action:
```

The interface is created using the Rich library, which provides styled panels, colored text, borders, and formatted output.

**Tip:** Felt is cheap in Naryn, at about 15 coins, and expensive in Samarkand, at about 45 coins. Silk is cheap in Kashgar, at about 40 coins, and expensive in Samarkand, at about 90 coins.

Find a good route and repeat it!

The game handles incorrect input without crashing. Letters and negative numbers when entering quantities, unknown items, attempts to carry too many items, and attempts to spend too much money produce clear error messages. Invalid menu choices are also handled without crashing.

## 4. Python Concepts Used

| Concept | Where it is used |
|---|---|
| External libraries (Rich) | `Console`, `Panel`, `Table`, `Prompt`, `IntPrompt`, and `box` for colored text, styled panels, tables, and safe user inputs. |
| Variables and constants | Constants such as `MAX_DAYS`, `CARGO_LIMIT`, `START_COINS`, and `TOWNS`. |
| Input and output | `Prompt.ask()` and `IntPrompt.ask()` for choices and numbers; `console.print()` for styled and colored output. |
| `if` / `elif` / `else` | Menu choices and checks in `buy()`, `sell()`, and `travel()`. |
| Loops | `while` loops for the game and `ask_number()`; `for` loops for markets, cargo, and scores. |
| Lists | `TOWNS`, achievements, visited towns, and scores. |
| Dictionaries | `BASE_PRICES` stores town and item prices; the player dictionary stores the name, coins, day, town, and cargo. |
| Functions | Each part of the game is handled by its own function. |
| Exceptions | `try` / `except ValueError` in `ask_number()` and `show_high_scores()`; `FileNotFoundError` is handled when there is no score file yet. |
| `random` module | `random.uniform()` changes prices; `random.random()`, `randint()`, and `choice()` are used for road events. |
| Files | `high_scores.txt` is written to in append mode (`"a"`) and read line by line. |
| Other tools | `enumerate()`, `abs()`, `.index()`, `sum()`, `sort()`, tuples, `.strip()`, `.lower()`, `.split()`, and `.replace()`. |

## 5. How the Code Works

### Game Data

- `TOWNS`, `BASE_PRICES`, `MAX_DAYS`, `CARGO_LIMIT`, `START_COINS`, `SCORE_FILE`, and `ACHIEVEMENTS` store the game's settings and data.
- `ITEM_COLORS` stores the Rich color formatting for each trading good.

### Player

- `new_player(name)` creates the player dictionary with starting values, including coins, cargo, achievements, tried menu options, and visited towns.
- `show_status(player)` displays the day, town, coins, and cargo inside a styled Rich panel.

### Market

- `make_prices(town)` generates prices that can be up to 20% above or below the town's base prices.
- `show_market(town, prices, player)` prints the price list in a Rich table with item names, current prices, and the items carried by the player.

### Buying and Selling

- `ask_number(message)` uses `IntPrompt` to keep asking until the player enters a valid number greater than or equal to zero.
- `buy(player, prices)` checks the item, the player's coins, and the available cargo space. It then updates the coins and cargo.
- `sell(player, prices)` checks the item and the quantity owned. It then updates the coins and cargo.

### Travel and Events

- `travel(player)` displays the available towns in a Rich table, checks the selection, calculates travel days using the distance between towns, moves the player, and calls `road_event()`.
- `road_event(player)` chooses a random event on the road and displays it in a colored Rich panel.
- `pick_cargo_item(player)` chooses a random item the player is carrying.

### Score

- `final_score(player, prices)` calculates the final score from the player's coins and the value of their cargo using the current prices.
- `save_score(name, score)` adds the player's name and score to `high_scores.txt`.
- `show_high_scores()` reads the score file, sorts the results, and displays the Top 5 merchants in a styled Rich leaderboard table.

### Main Game

- `main()` displays the welcome title card, asks for the player's name, creates a new player, runs the game loop, and shows the final score.
- It also saves the score, displays the leaderboard, and shows the achievement summary.

### Road Events

Road events have a 45% chance of occurring after each successful trip.

Events from the task:

- **Bandits:** You lose one fifth of your coins.
- **Mountain storm:** You lose one extra day.
- **Lost traveller:** The traveller gives you 20–60 coins.

Additional events:

- **Snow leopard:** It scares your horse, and you drop 1–3 items (up to the amount you are carrying).
- **Abandoned caravan:** You find 1–3 free items if you have enough cargo space.
- **Border guard:** You pay 5% of your coins as tax.

Each event is displayed in an individual Rich panel with a different border color to make it easier to recognize.

## 6. Bonus Challenge: Achievements

The game has 12 achievements.

When you unlock an achievement, the game displays a highlighted popup banner immediately. At the end, all achievements are shown in a formatted Rich table. `✅ Unlocked` means completed, and `🔒 Locked` means not completed.

- **First Steps** — Start your journey.
- **Window Shopper** — Open the market.
- **Curious Trader** — Try every menu option from 1 to 4.
- **Oops!** — Enter a choice that is not in the menu.
- **First Purchase** — Buy something.
- **First Profit** — Sell something and have more than 500 coins.
- **Full Cart** — Carry 20 items.
- **Explorer** — Visit all five towns.
- **Road Tested** — Survive your first road event.
- **Good Samaritan** — Help the lost traveller.
- **Rich Merchant** — Finish with 1,000 coins or more.
- **Survivor** — Play until all 30 days have passed without quitting early.

The `ACHIEVEMENTS` dictionary holds each achievement's title and description.

The player has a list of unlocked achievement keys. The `unlock(player, key)` function adds an achievement only once and displays a double-bordered gold Rich banner when it is unlocked.

The `check_menu_achievements(player, choice)` function tracks which menu options from 1 to 4 the player has tried and unlocks **Curious Trader** after all four have been used.

Other functions, including `buy()`, `sell()`, `travel()`, `road_event()`, and `main()`, call `unlock()` when the player meets an achievement's condition.

The `show_achievements(player)` function prints the final formatted table showing the player's complete achievement progress.