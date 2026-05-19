"""Arguments"""

def add(*args):
    return sum(args)

if __name__ == "__main__":
    print(add(1, 2, 3, 4, 1, 2, 3, 4))