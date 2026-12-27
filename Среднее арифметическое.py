def average(args):
    if not args:
        return 0
    return sum(args) / len(args)

print(average([1,2,3,4,5]))