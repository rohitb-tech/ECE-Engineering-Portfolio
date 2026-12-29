"""Build the 4-bit addition path of the ALU from full adders."""
def add(a, b):
    carry = total = 0
    for bit in range(4):
        x, y = (a >> bit) & 1, (b >> bit) & 1
        propagate = x ^ y
        total |= (propagate ^ carry) << bit
        carry = (x & y) | (propagate & carry)
    return total, carry


if __name__ == "__main__":
    for a in range(16):
        for b in range(16):
            value, carry = add(a, b)
            assert 16 * carry + value == a + b
    print("256 pairs passed. 15 + 1 gives", add(15, 1))
