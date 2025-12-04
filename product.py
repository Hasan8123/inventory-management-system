from datetime import datetime

class Product:
    def __init__(self, product_id: str, name: str, price: float, quantity: int):
        if not isinstance(product_id, str) or not product_id:
            raise ValueError("Product ID must be a non-empty string.")
        if not isinstance(name, str) or not name:
            raise ValueError("Name must be a non-empty string.")
        if not isinstance(price, (int, float)) or price <= 0:
            raise ValueError("Price must be a positive number.")
        if not isinstance(quantity, int) or quantity < 0:
            raise ValueError("Quantity must be a non-negative integer.")

        self.product_id = product_id
        self.name = name
        self.price = price
        self.quantity = quantity

    def to_dict(self):
        return {
            "product_id": self.product_id,
            "name": self.name,
            "price": self.price,
            "quantity": self.quantity,
            "type": self.__class__.__name__
        }

    def __repr__(self):
        return f"{self.__class__.__name__}(ID: {self.product_id}, Name: {self.name}, Price: {self.price}, Quantity: {self.quantity})"

class Electronics(Product):
    def __init__(self, product_id: str, name: str, price: float, quantity: int, brand: str, warranty_period: int):
        super().__init__(product_id, name, price, quantity)
        if not isinstance(brand, str) or not brand:
            raise ValueError("Brand must be a non-empty string.")
        if not isinstance(warranty_period, int) or warranty_period <= 0:
            raise ValueError("Warranty period must be a positive integer.")
        self.brand = brand
        self.warranty_period = warranty_period

    def to_dict(self):
        data = super().to_dict()
        data.update({
            "brand": self.brand,
            "warranty_period": self.warranty_period
        })
        return data

class Grocery(Product):
    def __init__(self, product_id: str, name: str, price: float, quantity: int, expiry_date: str):
        super().__init__(product_id, name, price, quantity)
        try:
            # Validate date format (YYYY-MM-DD) and convert to datetime object for internal use
            self.expiry_date = datetime.strptime(expiry_date, '%Y-%m-%d').date()
        except ValueError:
            raise ValueError("Expiry date must be in YYYY-MM-DD format.")

    def to_dict(self):
        data = super().to_dict()
        data.update({
            "expiry_date": self.expiry_date.strftime('%Y-%m-%d')
        })
        return data

class Clothing(Product):
    def __init__(self, product_id: str, name: str, price: float, quantity: int, size: str, material: str):
        super().__init__(product_id, name, price, quantity)
        if not isinstance(size, str) or not size:
            raise ValueError("Size must be a non-empty string.")
        if not isinstance(material, str) or not material:
            raise ValueError("Material must be a non-empty string.")
        self.size = size
        self.material = material

    def to_dict(self):
        data = super().to_dict()
        data.update({
            "size": self.size,
            "material": self.material
        })
        return data
