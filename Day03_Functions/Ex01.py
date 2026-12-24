def computepay(h, r):
    hrs = input("Enter Hours:")
    rate = input("Enter Rate")
    h = float(hrs)
    r = float(rate)
    if h > 40:
       Pay = (40*r)+(h-40)*(1.5*r)
    else:
        Pay = h*r
    return Pay


p = computepay(10, 20)
print("Pay", p)