class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.customer_count = 0
        # Map each product ID to its price for O(1) lookup
        self.price_map = {prod: price for prod, price in zip(products, prices)}

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customer_count += 1
        
        # Calculate the subtotal
        bill = 0
        for prod, qty in zip(product, amount):
            bill += self.price_map[prod] * qty
            
        # Apply percentage discount to every n-th customer
        if self.customer_count % self.n == 0:
            bill = bill * ((100 - self.discount) / 100)
            
        return float(bill)