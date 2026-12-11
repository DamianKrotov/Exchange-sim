from order_book import OrderBook

def test_buy_matches_lower_sell():
    book = OrderBook()
    book.add("sell", price=100, qty=5)
    trades = book.add("buy", price=101, qty=5)
    assert len(trades) == 1