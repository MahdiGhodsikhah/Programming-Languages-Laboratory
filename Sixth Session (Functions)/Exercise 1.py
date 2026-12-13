def prime_numbers(numbers):

    result = []

    for num in numbers:

        if num > 1:

            is_prime = True

            for i in range(2, num):
                if num % i == 0:
                    is_prime = False

            if is_prime:
                result.append(num)

    return result


numbers = [2, 4, 5, 8, 11, 13, 15, 17]

print(prime_numbers(numbers))
