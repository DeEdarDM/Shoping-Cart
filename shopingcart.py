def shopping_cart():
    print("=== Shopping Cart ===")
    
    cart = {}
    
    while True:
        print("\nOptions:")
        print("1. Add item")
        print("2. Remove item")
        print("3. View cart")
        print("4. Checkout")
        print("5. Exit")
        
        choice = input("Enter choice (1-5): ")
        
        if choice == "1":
            item = input("Enter item name: ").capitalize()
            price = float(input("Enter price of the item: "))
            qty = int(input("Enter quantity: "))
            
            if item in cart:
                cart[item]["qty"] += qty
                cart[item]["price"] = price
            else:
                cart[item] = {"price": price, "qty": qty}
            
            print(f"{qty} x {item} added to cart.")
        
        elif choice == "2":
            item = input("Enter item name to remove: ").capitalize()
            if item in cart:
                del cart[item]
                print(f"{item} removed from cart.")
            else:
                print("Item not found in cart.")
        
        elif choice == "3":
            if not cart:
                print("🛒 Your cart is empty.")
            else:
                print("\n--- Your Cart ---")
                total = 0
                for item, details in cart.items():
                    cost = details["price"] * details["qty"]
                    total += cost
                    print(f"{item}: {details['qty']} x {details['price']} = {cost}")
                print(f"Total: {total}")
        
        elif choice == "4":
            if not cart:
                print("🛒 Your cart is empty. Add items before checkout.")
            else:
                print("\n--- Checkout ---")
                total = 0
                for item, details in cart.items():
                    cost = details["price"] * details["qty"]
                    total += cost
                    print(f"{item}: {details['qty']} x {details['price']} = {cost}")
                print(f"Final Total: {total}")
                print("✅ Thank you for shopping with us!")
                break
        
        elif choice == "5":
            print("Exiting... Goodbye!")
            break
        
        else:
            print("Invalid choice! Try again.")


# Run the program
shopping_cart()
