# initialize variables
fib_prev = 1
fib_curr = 2
fib_sum = 2

# generate Fibonacci sequence and sum even terms
while fib_curr < 4000000:
    # generate next Fibonacci term
    fib_next = fib_prev + fib_curr
    # update variables
    fib_prev = fib_curr
    fib_curr = fib_next
    # add to sum if even
    if fib_curr % 2 == 0:
        fib_sum += fib_curr

print(fib_sum)