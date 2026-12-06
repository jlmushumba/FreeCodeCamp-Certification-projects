def fibonacci(n):
    if n < 0:
        return
    if n == 0:
        return 0
    if n == 1:
        return 1
    sequence = [0,1]
    for i in range (2, n+1):
        fib =   sequence[i - 1 ] +  sequence[i - 2]
        sequence.append(fib)

    return sequence.pop()

print(fibonacci(0))