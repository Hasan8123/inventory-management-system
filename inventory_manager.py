import json
from datetime import datetime
from product import Electronics, Grocery, Clothing, Product

class InventoryManager:
    def __init__(self, json_file="inventory.json"):
        self.json_file = json_file
        self.products = {}  # Dictionary to store products: {product_id: Product_object}
        self.load_inventory()

    def load_inventory(self):
        try:
            with open(self.json_file, 'r') as f:
                data = json.load(f)
                for product_id, product_data in data.items():
                    product_type = product_data.pop("type")
                    try:
                        if product_type == "Electronics":
                            product = Electronics(**product_data)
                        elif product_type == "Grocery":
                            product = Grocery(**product_data)
                        elif product_type == "Clothing":
                            product = Clothing(**product_data)
                        else:
                            print(f"Unknown product type: {product_type}")
                            continue
                        self.products[product_id] = product
                    except Exception as e:
                        print(f"Error loading product {product_id}: {e}")
        except FileNotFoundError:
            self.products = {}
        except json.JSONDecodeError:
            print("Error: inventory.json is empty or contains invalid JSON. Starting with empty inventory.")
            self.products = {}

    def save_inventory(self):
        with open(self.json_file, 'w') as f:
            json.dump({p_id: product.to_dict() for p_id, product in self.products.items()}, f, indent=4)

    def add_product(self, product: Product):
        if product.product_id in self.products:
            raise ValueError(f"Product with ID {product.product_id} already exists.")
        self.products[product.product_id] = product
        self.save_inventory()

    def remove_product(self, product_id: str):
        if product_id not in self.products:
            raise ValueError(f"Product with ID {product_id} not found.")
        del self.products[product_id]
        self.save_inventory()

    def update_stock(self, product_id: str, new_quantity: int):
        if product_id not in self.products:
            raise ValueError(f"Product with ID {product_id} not found.")
        if not isinstance(new_quantity, int) or new_quantity < 0:
            raise ValueError("New quantity must be a non-negative integer.")
        self.products[product_id].quantity = new_quantity
        self.save_inventory()

    def get_product_by_id(self, product_id: str):
        return self.products.get(product_id)

    def list_all_products(self):
        return list(self.products.values())

    def calculate_total_value(self):
        total_value = sum(product.price * product.quantity for product in self.products.values())
        return round(total_value, 2)

    def get_low_stock_products(self, threshold: int = 10):
        return [product for product in self.products.values() if product.quantity < threshold]

    def remove_expired_products(self):
        today = datetime.now().date()
        expired_ids = [
            product_id for product_id, product in self.products.items()
            if isinstance(product, Grocery) and product.expiry_date < today
        ]
        for product_id in expired_ids:
            del self.products[product_id]
        if expired_ids:
            self.save_inventory()
        return expired_ids

    def sell_product(self, product_id: str, quantity_sold: int):
        product = self.get_product_by_id(product_id)
        if not product:
            raise ValueError(f"Product with ID {product_id} not found.")
        if not isinstance(quantity_sold, int) or quantity_sold <= 0:
            raise ValueError("Quantity to sell must be a positive integer.")
        if product.quantity < quantity_sold:
            raise ValueError(f"Insufficient stock for {product.name}. Available: {product.quantity}, trying to sell: {quantity_sold}")
        
        product.quantity -= quantity_sold
        self.save_inventory()
        return product.quantity

    def restock_product(self, product_id: str, quantity_restocked: int):
        product = self.get_product_by_id(product_id)
        if not product:
            raise ValueError(f"Product with ID {product_id} not found.")
        if not isinstance(quantity_restocked, int) or quantity_restocked <= 0:
            raise ValueError("Quantity to restock must be a positive integer.")
        
        product.quantity += quantity_restocked
        self.save_inventory()
        return product.quantity

