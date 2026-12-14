from orders import load_orders

#tests for incorrect requests
# test 4: wrong side
with open("test4.txt","w") as f:
    f.write("X,100,99.5\n")
try:
    load_orders("test4.txt")
    assert False, "test 4 fails: no error for a wrong side"
except ValueError as e:
    assert "side" in str(e)
print("test 4 passes")

# test 5: negative quantity
with open("test5.txt","w") as f:
    f.write("B,-5,99.5\n")
try:
    load_orders("test5.txt")
    assert False, "test 5 fails: no error for a negative quantity"
except ValueError as e:
    assert "Quantity" in str(e)
print("test 5 passes")

# test 6: price is not a number
with open("test6.txt","w") as f:
    f.write("B,100,abc\n")
try:
    load_orders("test6.txt")
    assert False, "test 6 fails: no error for a price that is not a number"
except ValueError as e:
    assert "not a number" in str(e)
print("test 6 passes")

        
#tests for file writing        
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