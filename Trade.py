class Trade:
    def __init__(self,trade_id,buy_id,sell_id,qty,price):
        self.trade_id = trade_id
        self.buy_id = buy_id
        self.sell_id = sell_id
        self.qty = qty
        self.price = price

    def __str__(self):
        return f"Trade {self.trade_id}: {self.qty} at {self.price} (buy order {self.buy_id}, sell order {self.sell_id})"

#tests of the class
trade1 = Trade(1,1,1,68,71)
print(trade1)
trade2 = Trade(-1,-1,-1,-11,-12)
print(trade2)
#It works but we can have negative orders and prices and quantities...