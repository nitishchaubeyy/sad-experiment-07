# inventory_denial_sim.py
import time

class EcommerceWebsite:
    """
    A simple class to simulate an e-commerce website's inventory.
    This is our "toy store".
    """
    def __init__(self):
        self.products = {
            'popular_toy_01': {'name': 'Super Toy', 'stock': 10}
        }
        print("--- Toy Store is open for business! ---")
        print(f"Initial stock for Super Toy: {self.products['popular_toy_01']['stock']}\n")

    def add_to_cart(self, product_id):
        """ Simulates adding an item to a cart, holding the stock. """
        if self.products[product_id]['stock'] > 0:
            self.products[product_id]['stock'] -= 1
            # In a real website, this item would be held in a session cart for a limited time.
            return True
        else:
            return False

    def get_stock(self, product_id):
        return self.products[product_id]['stock']


def shopping_bot_attack(store, product_id):
    """
    Simulates bots adding all available stock to their carts.
    These are the "mischievous kids".
    """
    print("--- A bot attack has started! ---")
    bots = store.get_stock(product_id)
    print(f"Bots are trying to add all {bots} items to their carts...\n")
    time.sleep(1)

    for i in range(bots):
        if store.add_to_cart(product_id):
            print(f"Bot #{i+1} added '{store.products[product_id]['name']}' to cart.")
            print(f"Remaining stock: {store.get_stock(product_id)}")
            time.sleep(0.2)
        else:
            break
    
    print("\n--- Bot attack finished. All stock is being held in carts. ---\n")
    time.sleep(1)


def legitimate_user_purchase(store, product_id):
    """
    Simulates a real user trying to buy the product after the attack.
    This is "you", the real customer.
    """
    print("--- A legitimate user arrives to buy the toy... ---")
    time.sleep(1)
    
    print("User is trying to add the 'Super Toy' to their cart...")
    time.sleep(1)

    if store.add_to_cart(product_id):
        print("\n✅ Success! User was able to purchase the toy.")
    else:
        print(f"\n❌ FAILED: The item is out of stock. Stock level: {store.get_stock(product_id)}")
        print("The legitimate user was a victim of a Denial of Inventory attack.")


if __name__ == "__main__":
    # 1. Create our store
    my_store = EcommerceWebsite()
    
    # 2. Launch the bot attack
    shopping_bot_attack(my_store, 'popular_toy_01')
    
    # 3. A real user tries to make a purchase
    legitimate_user_purchase(my_store, 'popular_toy_01')