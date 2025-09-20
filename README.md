# Experiment 7: Denial of Inventory Simulation

[cite_start]This project simulates an **OAT-021 Denial of Inventory** attack on a conceptual e-commerce website, as described in the lab manual[cite: 56].

## Simulation Logic

The Python script (`inventory_denial_sim.py`) demonstrates the attack with three components:

1.  **E-commerce Store**: A class that simulates a store with a limited stock of a popular product.
2.  [cite_start]**Bot Attack**: A function that mimics automated bots adding all available stock to their shopping carts without completing the purchase, thus depleting the available inventory for legitimate users[cite: 29, 30].
3.  **Legitimate User**: A function that simulates a real user attempting to purchase the item after the bot attack, only to find it out of stock.

This simulation fulfills the primary aim of implementing a Denial of Inventory attack. [cite_start]The lab manual also discusses related threats that could be used in conjunction with this attack, such as **OAT-005 Scalping** (bots buying out inventory to resell) and **OAT-019 Account Creation** (bots creating fake accounts to facilitate attacks)[cite: 52, 54].

## Proof of Execution

The screenshot below shows the output of the simulation. It clearly demonstrates the bot attack depleting the stock from 10 to 0, followed by the legitimate user's purchase attempt failing as a direct result.

![Execution Output](output.png)