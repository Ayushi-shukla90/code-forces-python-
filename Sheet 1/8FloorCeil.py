import math
A, B = map(int, input().split())
floor_result = math.floor(A / B)
ceil_result = math.ceil(A / B)
round_result = math.floor((A / B) + 0.5)
print(f"floor {A} / {B} = {floor_result}")
print(f"ceil {A} / {B} = {ceil_result}")
print(f"round {A} / {B} = {round_result}")
