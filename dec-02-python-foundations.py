#**Exercise 1 — A test case in variables (15 min)**
#Store a test case as variables: its name (str), the number of steps (int),
#whether it passed (bool), and its steps as a list. Print each one with a label,
#e.g. `print("Test:", test_case_name)`. Then change the passed value to `False`
#and print it again.

test_case_name ="Login Test"
number_of_steps= 5
passed = False
steps = ["Open browser", "Navigate to login page", "Enter username and password", "Click login button", "Verify dashboard"]
print("Test:", test_case_name)
print("whether it passed",passed)

# #**Exercise 2 — POS checkout total (25 min)**
# #A POS till: `item_price = 24.99`, `quantity = 2`, `tax_rate = 0.08`.
# #Calculate the subtotal, the tax, and the total, and print all three.
# #Then add an `if / else`: if the total is over 50, print "Free gift wrap";
# otherwise print "No gift wrap". Try changing the quantity to 3 and run it again
# — the answer should change without you rewriting the maths.


item_price = 24.99
quantity = 2
tax_rate = 0.08
subtotal = item_price*quantity
tax = subtotal*tax_rate
total = subtotal + tax
if total >50:
    print("Free gift wrap")
else:
    print("No gift wrap")

# **Exercise 3 — Pass / fail checker (20 min)**
# Write variables `expected_total = 53.98` and `actual_total = 53.98`.
# Use `if actual_total == expected_total:` to print `"PASS"`, otherwise print
# `"FAIL — expected 53.98, got <actual>"`. Then change `actual_total` to a
# different number, run it again, and confirm it prints FAIL.


expected_total = 53.98
actual_total = 53.98
if actual_total == expected_total:
    print("PASS")
else:
    print(f"FAIL — expected {expected_total}, got {actual_total}")