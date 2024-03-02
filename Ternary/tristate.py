import math

def alpha(a, n):
    value = round(math.exp((a-1)*math.log(3)))
    print(f" + {value}", end='')
    return n - value

def beta(a, n):
    value = round(math.exp(a*math.log(3)))
    print(f" + {value}", end='')
    return n - value

def gamma(a, n):
    value = round(math.exp((a-1)*math.log(3)))
    print(f" - {value}", end='')
    return n - value

def delta(a, n):
    value = round(math.exp(a*math.log(3)))
    print(f" - {value}", end='')
    return n - value

def positive(n):
    a = 0
    while True:
        if n < round(math.exp(a*math.log(3))):
            b = round(math.exp(a*math.log(3)) - n)
            if b > round((math.exp(a*math.log(3)) - 1) / 2):
                n = alpha(a, n)
            else:
                n = beta(a, n)
            break
        elif n == round(math.exp(a*math.log(3))):
            print(f" + {round(math.exp(a*math.log(3)))}", end='')
            return 0  # Decomposition complete
        a += 1
    return n

def negative(n):
    n = -n
    a = 0
    while True:
        if n < round(math.exp(a*math.log(3))):
            b = round(math.exp(a*math.log(3)) - n)
            if b > round((math.exp(a*math.log(3)) - 1) / 2):
                n = gamma(a, n)
            else:
                n = delta(a, n)
            break
        elif n == round(math.exp(a*math.log(3))):
            print(f" - {round(math.exp(a*math.log(3)))}", end='')
            return 0  # Decomposition complete
        a += 1
    return -n

def process(n):
    if n < 0:
        return negative(n)
    elif n == 0:
        print(" 0", end='')
        return 0  # Decomposition complete
    else:
        return positive(n)

def main():
    choice = 'y'
    while choice.lower() == 'y':  # Corrected loop condition
        n = float(input("\nEnter your number (negative also allowed): "))
        print(f"{round(n)} = ", end='')
        while n != 0:
            n = process(n)
        print("\n\nq to quit, y to continue crunching")  # Corrected prompt for clarity
        choice = input()
    print("\n As designed by Abhijit Bhattacharjee 20 Sept 1996")

if __name__ == "__main__":
    main()
