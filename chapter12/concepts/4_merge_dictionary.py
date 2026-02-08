dic1 = {"a":3, "b":10}
dic2 = {"c": 1, "d":5}

result = dic1 | dic2
print(result)

# also we can use multiple context managers using the parenthesised context manager

with(
    open("file1.txt") as f1,
    open("file2.txt") as f2,
    open("file3.txt") as f3
):
    pass
    # processing