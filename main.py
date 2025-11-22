x=5
print(type(x))
if (type(x)is int):
    print("true")
else:
    print("false")
y=5.0
if (type(y) is not float):
    print("true")
else:
    print("false")
a=20
b=20
if a is b:
    print("a and b is same identity")
b=30
if a is not b:
    print("a and b will have different identity")