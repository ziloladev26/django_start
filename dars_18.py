def is_prime(n):
    if n < 2:
        return False
    for i in range(2,int(n**0.5)+1):
        if n % i == 0:
            return False
        return True
def prime_generator():
    number = 2
    while True:
        if is_prime(number):
            yield number
        number += 1
primes= prime_generator()
for _ in range(6):
       print(next(primes))

import itertools
def password_generator(input_string):
    for pwd in itertools.permutations(input_string):
     yield ''.join(pwd)

input_string = "abs"
passwords = password_generator(input_string)

for _ in range(6):
    print(next(passwords))

def fibonacci_generator():
     a, b= 0,1
     while True:
         yield a
         a, b = b, a + b

fib = fibonacci_generator()

for son in range(10):
    son = next(fib)
    print(son)

import itertools

def group_generator(lst,n):
  for group in itertools.combinations(lst,n):
        yield group

my_list = [1,2,3,4]
n = 2

groups=group_generator(my_list,n)
for group in groups:
    print(group)

