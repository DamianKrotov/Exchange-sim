def load_orders(path):
    items = []
    with open(path) as f:
        for line in f: 
            line = line.strip()        
            if not line:                 
                continue
            parts = line.split(",")        #skip empty lines and split by comma
            name = parts[0].strip()
            quantity = int(parts[1])
            price = float(parts[2])
            items.append((name,quantity,price))
    return items
        
        
with open("test1.txt","w") as f:
    f.write("B,100,99.5\nS,50,100.25\n")
assert load_orders("test1.txt") == [("B", 100, 99.5), ("S",50,100.25)]
print("test 1 passes")

with open("test2.txt", "w") as f:
    f.write("B,100,99.5\n\nS,50,100.25\n")
assert load_orders("test2.txt") == [("B", 100, 99.5), ("S",50,100.25)]
print("Test 2 passes")
with open("test3.txt", "w") as f:
    f.write("")
assert load_orders("test3.txt") == []
print("Test 3 passes")