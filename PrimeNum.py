
num = int(input("Enter a number: "))
#(primes are > 1)
if num > 1:
    # Loop only up to the square root of num for efficiency
    for i in range(2, int(num**0.5) + 1):
        # Check if num is divisible by any number
        if num % i == 0:
            print(f"{num} is not a prime number.")
            break
    else:
        #  no divisors were found then prime
        print(f"{num} is a prime number.")
else:
   
    print(f"{num} is not a prime number.")