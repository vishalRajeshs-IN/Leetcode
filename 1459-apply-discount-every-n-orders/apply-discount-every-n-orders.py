class Cashier:
    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount_factor = (100 - discount) / 100
        self.customer_count = 0
        # Map product ID to its price for O(1) lookups
        self.price_map = dict(zip(products, prices))

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customer_count += 1
        
        # Calculate the subtotal
        subtotal = sum(self.price_map[prod_id] * qty for prod_id, qty in zip(product, amount))
        
        # Apply discount if this is every n-th customer
        if self.customer_count % self.n == 0:
            return subtotal * self.discount_factor
            
        return float(subtotal)