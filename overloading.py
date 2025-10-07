def add(*args):
    if all(isinstance(x, (int, float)) for x in args):
        return sum(args)
    else:
        return ' '.join(str(x) for x in args)

# Test cases
print(add(10, 20))         # 30
print(add(10, 20, 30))     # 60
print(add(10.5, 20.1))     # 30.6
print(add("Hello", 20))    # Hello 20
