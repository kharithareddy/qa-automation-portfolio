#for loop** — do the same thing once for each item in a list.

test_names = ["Login", "Search", "Checkout"]
for name in test_names:
    print("Running:", name)

#  while loop** — keep going while a condition is true. Make sure the condition
# can become false, or the loop never stops.
# ```python
attempts = 0
while attempts < 3:
    print("Try", attempts + 1)
    attempts = attempts + 1


# **Lists, a little more** — add with `.append()`, count with `len()`,
# pick one item by its position (positions start at 0).
# ```python
cart = ["shirt", "shoes"]
cart.append("hat")
print(len(cart)) # 3
print(cart[0]) # shirt


# **Dictionaries, a little more** — look a value up by its label, add a new label,
# and loop over the labels and values together.
# ```python
order = {"total": 49.99, "paid": True}
order["items"] = 3
print(order["total"])
for key, value in order.items():
    print(key, value)


# **Functions** — give a repeated job a name, so you can call it instead of
# rewriting it. A function takes inputs (parameters) and can give back a result
# with `return`.
# ```python
def is_pass(expected, actual):
 if actual == expected:
    return "PASS"
 else:
    return "FAIL"

print(is_pass(53.98, 53.98)) # PASS
print(is_pass(53.98, 50.00)) # FAIL


# A function does nothing until you call it. Keep functions small: one job each.


# **Exercise 1 — Loop through test results (20 min)**
# Make a list of three dictionaries, one per test case, each with a `name`
# and a `passed` value (`True` or `False`), e.g.
# `{"name": "Login", "passed": True}`.
# Use a `for` loop to print each test name with PASS or FAIL. Count how many
# passed and how many failed, and print a summary line at the end, e.g.
# `2 passed, 1 failed`. Try changing one `passed` value and run it again —
# the summary should change without you rewriting the loop.
test_cases = {"Login": True,"Search": False,"Checkout": True}
passed_count = 0
failed_count = 0
for key,value in test_cases.items():
    if value == True:
        print(f"{key} PASS")
        passed_count += 1
    else:
        print(f"{key} FAIL")
        failed_count += 1
print(f"{passed_count} passed, {failed_count} failed")

# **Exercise 2 — A checkout function (20 min)**
# Write a function `checkout_total(item_price, quantity, tax_rate)` that
# returns the total: subtotal plus tax. Call it three times with different
# POS examples and print each total, e.g. price 24.99, quantity 2, tax 0.08.
# Then add an `if / else` after one call: if the total is over 50, print
# "Free gift wrap"; otherwise print "No gift wrap". Reuse the same function
# for all three calls — do not copy the maths three times.

def checkout_total(item_price, quantity, tax_rate):
    subtotal = item_price * quantity
    tax = subtotal * tax_rate
    total = subtotal + tax
    if total > 50:
      print ("Free gift wrap")
    else:
      print("No gift wrap")

checkout_total(24.99,3,9.5)
checkout_total(14.99,3,9.5)
checkout_total(1.99,3,1.5)      



# **Exercise 3 — A cart as a list of dictionaries (20 min)**
# Make a cart as a list of dictionaries, e.g.
# `{"item": "shirt", "price": 24.99, "qty": 2}` and
# `{"item": "shoes", "price": 39.99, "qty": 1}`.
# Use a `for` loop to print one line per item (`shirt x2 = 49.98`) and add up
# the subtotal as you go. Then print the subtotal, the tax at 8%, and the
# grand total. Check your answer by hand: subtotal 89.97, tax 7.20, total 97.17.
# (Use `round(total, 2)` when you print money, so you see 97.17 and not a long
# decimal.)