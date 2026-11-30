World        : Silk Road Trader
Bonus        : Challenge - Achievements


---------------------------------------------------------------------
1. WHAT IS THIS PROJECT?
---------------------------------------------------------------------
Silk Road Trader is a small text game that runs in the terminal.
The player is a merchant who travels along the ancient Silk Road,
buying goods in towns where they are cheap and selling them in towns
where they are expensive.

The player has 30 days. At the end, the game adds up the coins plus
the value of the cargo. This is the final score. The score is saved
in a file, and the Top 5 merchants are shown, so players can compete
with each other.

The route has five towns, in this order:

   Kashgar --- Tash Rabat --- Naryn --- Osh --- Samarkand

Goods : silk, tea, spices, felt
Dangers: bandits, mountain storms (and more, see section 5)


---------------------------------------------------------------------
2. HOW TO RUN THE GAME
---------------------------------------------------------------------
Requirements: Python 3 (no extra libraries are needed).

  1. Put silk_road.py in a folder.
  2. Open a terminal in that folder.
  3. Type:

        python silk_road.py

     (On some computers: python3 silk_road.py)

The file high_scores.txt is created automatically after the first game.


---------------------------------------------------------------------
3. HOW TO PLAY
---------------------------------------------------------------------
- You start in Naryn with 500 coins.
- Your horse can carry 20 items in total.
- Each turn the game shows the day, town, coins and cargo, then asks
  you to choose from the menu:

     1. Market  - shows the prices in the current town
     2. Buy     - type the item name, then how many
     3. Sell    - type the item name, then how many
     4. Travel  - choose a town number from the list
     5. Quit    - end the game (your score still counts)

- Travelling one town along the route costs one day. Going from
  Kashgar to Samarkand costs 4 days.
- Prices change a little (up to 20%) every time you arrive in a town.
- After each trip something may happen on the road.
- The game ends after day 30, or when you choose Quit.

Example:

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

Tip: felt is cheap in Naryn (about 15 coins) and expensive in
Samarkand (about 45 coins). Silk is cheap in Kashgar (about 40) and
expensive in Samarkand (about 90). Find a good route and repeat it!

The game never crashes on wrong input. Letters, negative numbers,
unknown items, too many items or too little money all give a
message, and the game asks again.


---------------------------------------------------------------------
4. WHAT WE USED (Python concepts from the course)
---------------------------------------------------------------------
Concept                    Where we used it
-------------------------  ------------------------------------------
Variables and constants    MAX_DAYS, CARGO_LIMIT, START_COINS, TOWNS
Input and output           input() for choices, print() with f-strings
                           and formatting like {item:<8} and {price:>4}
if / elif / else           menu choices, checks in buy(), sell(), travel()
Loops                      while loop for the game and for ask_number();
                           for loops for markets, cargo and scores
Lists                      TOWNS (route order), achievements, visited
                           towns, list of scores
Dictionaries               BASE_PRICES (town -> item -> price), the
                           player (name, coins, day, town, cargo)
Functions                  every part of the game is its own function
Exceptions                 try/except ValueError in ask_number() and
                           show_high_scores(); FileNotFoundError when
                           there is no score file yet
random module              random.uniform() for price changes,
                           random.random() / randint() / choice() for
                           road events
Files                      high_scores.txt: written with mode "a",
                           read line by line
Other                      enumerate(), abs(), .index(), sum(), sort(),
                           tuples, .strip(), .lower(), .split()


---------------------------------------------------------------------
5. HOW THE CODE WORKS (functions)
---------------------------------------------------------------------
Game data (top of the file)
  TOWNS, BASE_PRICES, MAX_DAYS, CARGO_LIMIT, START_COINS, ACHIEVEMENTS

Player
  new_player(name)        Makes the player dictionary with start values.
  show_status(player)     Prints day, town, coins and cargo.

Market
  make_prices(town)       New random prices, up to 20% above or below
                          the base price of the town.
  show_market(town, ...)  Prints the price list in neat columns.

Buying and selling
  ask_number(message)     Asks until the user types a number >= 0.
  buy(player, prices)     Checks item, coins and free space on the
                          horse, then updates coins and cargo.
  sell(player, prices)    Checks item and amount owned, then adds the
                          money and removes the items.

Travel and events
  travel(player)          Shows numbered towns, checks the choice,
                          counts days with abs(index difference),
                          moves the player, then calls road_event().
  road_event(player)      Random event on the road (see below).
  pick_cargo_item(player) Chooses a random item the player is carrying.

Score
  final_score(...)        Coins + value of the cargo at current prices.
  save_score(name, score) Adds "name,score" to high_scores.txt.
  show_high_scores()      Reads the file and prints the Top 5.

Main
  main()                  Banner, name, game loop, final score.

Road events (45% chance after every trip)
  Given in the task:
    - Bandits           lose 1/5 of your coins
    - Mountain storm    lose one extra day
    - Lost traveller    he gives you 20-60 coins
  Our own events:
    - Snow leopard      scares the horse, you drop 1-3 items
    - Abandoned caravan you find 1-3 free items (if there is room)
    - Border guard      you pay 5% of your coins as tax


---------------------------------------------------------------------
6. BONUS CHALLENGE: ACHIEVEMENTS
---------------------------------------------------------------------
The game has 12 achievements. When you unlock one, the game prints a
message. At the end, all achievements are shown: [x] = unlocked,
[ ] = locked.

  First Steps      start your journey
  Window Shopper   open the market
  Curious Trader   try every menu option 1 to 4
  Oops!            type a choice that is not in the menu
  First Purchase   buy something
  First Profit     sell and end up with more than 500 coins
  Full Cart        carry 20 items
  Explorer         visit all five towns
  Road Tested      survive your first road event
  Good Samaritan   help the lost traveller
  Rich Merchant    finish with 1000 coins or more
  Survivor         play all 30 days (do not quit early)

How it works in the code: the ACHIEVEMENTS dictionary holds the title
and description of each one. The player has a list of unlocked keys.
The function unlock(player, key) adds a key only once and prints the
message. Other functions (buy, sell, travel, road_event, main) call
unlock() when the condition is true. show_achievements() prints the
final list.


---------------------------------------------------------------------
