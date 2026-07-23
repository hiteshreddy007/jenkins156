def is_prime(n):
    """Return True if n is a prime number."""
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True


def sum_primes_up_to(limit):
    """Return the sum of all prime numbers from 2 up to limit."""
    return sum(n for n in range(2, limit + 1) if is_prime(n))


def sum_given_primes(numbers):
    """Return the sum of numbers from the list that are prime."""
    return sum(n for n in numbers if is_prime(n))


if __name__ == '__main__':
    limit = int(input('Enter an upper limit to sum primes up to: '))
    total = sum_primes_up_to(limit)
    print(f'Sum of prime numbers up to {limit} is {total}')

    values = input('Enter comma-separated numbers to sum only primes from the list: ')
    numbers = [int(x.strip()) for x in values.split(',') if x.strip()]
    primes_sum = sum_given_primes(numbers)
    print(f'Sum of primes in the list is {primes_sum}')
