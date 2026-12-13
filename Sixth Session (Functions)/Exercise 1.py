def is_prime(number):
    if number < 2:
        return False

    for i in range(2, number):
        if number % i == 0:
            return False

    return True


def filter_primes(numbers):
    prime_numbers = []

    for number in numbers:
        if is_prime(number):
            prime_numbers.append(number)

    return prime_numbers


# اجرای برنامه
numbers = [2, 3, 4, 5, 6, 7, 8, 9, 11]

result = filter_primes(numbers)

print("Prime numbers:", result)
