def check_divisor(number):
    number = abs(number)
    divisor = []
    for i in range(1, number+1):
        if number % i == 0:
            divisor.append(i)
    return divisor

number = int(input("Enter an integer:"))
divisors = check_divisor(number)
print(f"The divisors of {number} are: {divisors}")