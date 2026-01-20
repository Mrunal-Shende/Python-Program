#swapppig of two variable
a=5
b=15
temp=a
a=b
b=temp
print(f"After Swap using 3rd variable: a = {a}, b = {b}")

# Swapping without using third variable
a, b = b, a
print(f"After Swap without 3rd variable: a = {a}, b = {b}")
