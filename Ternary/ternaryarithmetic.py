MAXLEN = 50
def validate_input(a):
    if not isinstance(a, list) or not all(isinstance(x, int) and x in (-1, 0, 1) for x in a):
        raise ValueError("Input must be a list of integers with values -1, 0, or 1.")
        
def zero():
    return [0] * MAXLEN, 0

def copy(a):
    return a[:], len(a)

def negate(a):
    return [-x for x in a], len(a)

def add(a, b):
    c = [0] * MAXLEN
    carry = 0
    i = 0
    lena, lenb = len(a), len(b)
    while carry != 0 or i < lena or i < lenb:
        c[i] += carry
        if i < lena:
            c[i] += a[i]
        if i < lenb:
            c[i] += b[i]
        if c[i] > 1:
            c[i] -= 3
            carry = 1
        elif c[i] < -1:
            c[i] += 3
            carry = -1
        else:
            carry = 0
        i += 1
        if i >= MAXLEN and carry != 0:
            raise OverflowError("Overflow error!")
    while i > 0 and c[i-1] == 0:
        i -= 1
    return c[:i], i

def sub(a, b):
    neg_b, _ = negate(b)
    return add(a, neg_b)

def mul(a, b):
    c, _ = zero()
    for i, digit in enumerate(a):
        if digit != 0:
            temp, lent = add(c, b) if digit == 1 else sub(c, b)
            c, _ = copy(temp)
        if i < len(a) - 1:
            b = [0] + b
            if len(b) > MAXLEN:
                raise OverflowError("Overflow error in multiplication!")
    return c, len(c)

def BTtodecimal(a):
    result = 0
    for i, digit in enumerate(a):
        result += digit * (3 ** i)
    return result

def decimaltoBT(value):
    result = []
    while value != 0:
        remainder = value % 3
        value = value // 3
        if remainder == 2:  # Adjust for balanced ternary
            remainder = -1
            value += 1
        result.append(remainder)
    return result[::-1], len(result[::-1])

def printnum(a):
    print(''.join(f"({x})" for x in a))

# Example usage
a, lena = decimaltoBT(4)
b, lenb = decimaltoBT(5)
c, lenc = add(a, b)
printnum(c)  # Expected output: (1)(-1)(1)

def div(a_in, b_in):
    if len(b_in) == 0:
        raise ZeroDivisionError("Division by zero error!")
    if len(a_in) == 0:
        return [], 0, []

    a = a_in[:]
    b = b_in[:]
    c = [0] * MAXLEN
    pos = 0
    digit = -1

    # Define plus_one for the adjustment
    plus_one = [1] + [0] * (MAXLEN - 1)  # Adjusted to fit the MAXLEN

    # Align b appropriately
    while len(b) < len(a) + 1:
        b = [0] + b
        pos += 1
    while len(b) > len(a) + 1:
        b = b[1:]
        pos -= 1

    if pos >= 0:
        lenc = pos + 1  # Initial guess at length of result
    else:
        lenc = 0

    while len(a) > 0 and pos >= 0:
        # Decide whether to try +b or -b
        if a[-1] == b[-1]:
            digit = -digit
            b = [-x for x in b]  # b = -b

        # temp = a + b
        temp, _ = add(a, b)
        if compare(a, temp) >= 0:  # Use compare function to decide if we should accept the digit
            # Accept digit
            a = temp[:]
            c[pos] = digit
        else:
            # Don't accept digit
            c[pos] = 0
        pos -= 1
        b = b[1:]  # dshift

    # Correct the length of the result
    while lenc > 0 and c[lenc-1] == 0:
        lenc -= 1

    # Ensure that the remainder is the same sign as a_in
    if len(a) > 0:
        if a_in[-1] != a[-1]:
            if a_in[-1] == b_in[-1]:
                a, _ = add(a, b_in)
                c, _ = sub(c, plus_one)
            else:
                a, _ = sub(a, b_in)
                c, _ = add(c, plus_one)

    return c[:lenc], lenc, a

def compare(a, b):
    if len(a) > len(b):
        return 1
    if len(a) < len(b):
        return -1
    # Compare from most significant digit
    for i in range(len(a)-1, -1, -1):
        if a[i] > b[i]:
            return 1
        elif a[i] < b[i]:
            return -1
    return 0
