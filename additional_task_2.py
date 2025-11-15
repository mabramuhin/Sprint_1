def digit_root(num):
    while len(str(num)) > 1:
        digits_sum = 0
        for i in str(num):
            digits_sum += int(i)
        num = digits_sum
    return num