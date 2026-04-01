def move_num(n):
    if n == 1:
        return 1
    else:
        return 2*move_num(n-1) + 1
