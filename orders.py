import math

#Order class
class Order:
    def __init__(self,order_id,arrival_number, side, qty, price):
        self.order_id = order_id
        self.side = side
        self.qty = qty
        self.price = price
        self.arrival_number = arrival_number
    def __str__(self):
        return f"Order {self.order_id} of the arrival {self.arrival_number}: {self.side} {self.qty} @ {self.price}"

def load_orders(path):
    """Checks that the orders have proper side, price, and quantity. Return a clean list in the format "{Side},{Quantity},{Price}"""
    items = []
    #Formatting the orders correctly
    with open(path) as f:
        for line in f: 
            line = line.strip()        
            if not line:                 
                continue
            parts = line.split(",")        #skip empty lines and split by comma
            name = parts[0].strip()
            quantity = parts[1]
            price = parts[2]
            items.append((name,quantity,price))
    #Now we will check if there are issues with the orders
        counter = 1 #what tuple we are on
        orders = []
        for side,q,p in items:
            if side not in ("B","S"):
                raise ValueError(f"Impossible side, you have to use B or S, error in line {counter}, got '{side}")
            try:
                quantity = int(q)
            except ValueError:
                raise ValueError(f"Quantity is not a whole number, error in order {counter}, got {q.strip()}'")
            if quantity <= 0:
                raise ValueError(f"Quantity must be above 0, error in order {counter}, got '{quantity}'")
            
            #check for price
            try:
                price = float(p)
            except ValueError:
                raise ValueError(f"Price is not a number, error in order {counter}, got '{p.strip()}'")
            if not math.isfinite(price) or price <= 0:     #isfinite catches nan and inf
                raise ValueError(f"Price must be a number above 0, error in order {counter}, got '{p.strip()}'")

            orders.append(Order(counter, counter, side,quantity,price)) #keeps track of order ID as well
            counter += 1 #used to determine the line
    return orders