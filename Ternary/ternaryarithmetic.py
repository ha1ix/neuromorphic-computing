MAXLEN = 50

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
