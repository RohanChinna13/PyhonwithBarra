num_tup = tuple(int(num) for num in input().split())
num = int(input())

if num in num_tup:
    index_num = num_tup.index(num)
    print(f"Index of {num} is {index_num}")
else:
    print(f"{num} is not in the tuple")