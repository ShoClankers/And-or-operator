a = 10
b = 12
c = 0

if a and b and c:
    print("All the numbers have boolean value as True")
else:
    print("At least one of the numbers has boolean value as False")

    a = 10
    b = -10
    c = 0

if a > 0 or b > 0:
    print("At least one of the numbers is greator than zero")
else:
    print("No numbers is greator than zero")

    if b > 0 or c > 0:
        print("Either of the numbers is greator than 0")
    else:
        print("Neither of the numbers is greator than 0")
