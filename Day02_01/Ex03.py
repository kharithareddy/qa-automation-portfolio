hrs = input("Enter Hours:")
h = float(hrs)
rate = input("Enter Rate:")
r = float(rate)
pay  = h*r
if h <= 40:
    pay = h * r
    print(pay)
else :
    pay = (h-40)*(1.5*r)+(40*r)
    p = float(pay)
    print(p)