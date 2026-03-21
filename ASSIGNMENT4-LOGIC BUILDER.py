'''
Assignment Number (17th Feb 2026)
Assignment Name : Logic Builder
Description : Print numbers 1-50 using FizzBuzz logic.
'''

def fizzbuzz():
    fizz = 0
    buzz = 0
    fizzbuzz_count = 0
    for i in range(1, 51):
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz")
            fizzbuzz_count += 1
        elif i % 3 == 0:
            print("Fizz")
            fizz += 1
        elif i % 5 == 0:
            print("Buzz")
            buzz += 1
        else:
            print(i)
    print("Fizz count:", fizz)
    print("Buzz count:", buzz)
    print("FizzBuzz count:", fizzbuzz_count)
fizzbuzz()