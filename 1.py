def numberOfBits(n):
    ones = 0
    zeros = 0
    while (n):
        if (n % 2 == 1):
            ones += 1
        else:
            zeros += 1
        n = n // 2  # This removes the remainder/last bit
    print("\nOnes =", ones, "\nZeros =", zeros)

number = int(input("Enter your number: "))
numberOfBits(number)