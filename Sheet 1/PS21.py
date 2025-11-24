N = input().strip()
if '.' in N:
    integer_part, decimal_part = N.split('.')
    if int(decimal_part) == 0:
        print("int", int(integer_part))
    else:
        print("float", int(integer_part), "." + decimal_part)
else:
    print("int", int(N))
