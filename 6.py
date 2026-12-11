
class Restaurant:
    def __init__(self):
        self.menu_items = {}
        self.book_table = []
        self.customer_orders = []

    def add_item_to_menu(self, item, price):
        self.menu_items[item] = price

    def book_tables(self, customer_name, table_number):
        reservation = {
            "customer": customer_name,
            "table": table_number
        }
        self.book_table.append(reservation)

    def customer_order(self, customer_name, item):
        order = {
            "customer": customer_name,
            "item": item
        }
        self.customer_orders.append(order)

    def print_menu(self):
        print("Menu:")
        for item, price in self.menu_items.items():
            print(item, ":", price)

    def print_reservations(self):
        print("\ntable reservations:")
        for reservation in self.book_table:
            print(reservation)

    def print_orders(self):
        print("\ncustomer orders:")
        for order in self.customer_orders:
            print(order)


restaurant = Restaurant()
restaurant.add_item_to_menu("Pizza", 100)
restaurant.add_item_to_menu("Burger", 80)
restaurant.add_item_to_menu("Pasta", 90)
restaurant.book_tables("Amr", 1)
restaurant.book_tables("Ali", 2)
restaurant.customer_order("Amr", "Pizza")
restaurant.customer_order("Ali", "Burger")
restaurant.print_menu()
restaurant.print_reservations()
restaurant.print_orders()
