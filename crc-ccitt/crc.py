# Error detection using CRC-CCITT (16-bit)
# Generator polynomial: x^16 + x^12 + x^5 + 1  ->  10001000000100001

GENERATOR = "10001000000100001"


def mod2_div(dividend, divisor):
    rem = list(dividend[:len(divisor)])
    for i in range(len(divisor), len(dividend) + 1):
        if rem[0] == "1":
            rem = [str(int(a) ^ int(b)) for a, b in zip(rem, divisor)]
        rem.pop(0)
        if i < len(dividend):
            rem.append(dividend[i])
    return "".join(rem)


def encode(data):
    padded = data + "0" * (len(GENERATOR) - 1)
    crc = mod2_div(padded, GENERATOR)
    return crc, data + crc


def check(codeword):
    rem = mod2_div(codeword, GENERATOR)
    return rem, "1" not in rem


if __name__ == "__main__":
    data = input("Enter data bits: ")
    crc, codeword = encode(data)
    print(f"Generator polynomial : {GENERATOR}")
    print(f"CRC (remainder)      : {crc}")
    print(f"Transmitted codeword : {codeword}")

    received = input("\nEnter received codeword: ")
    rem, ok = check(received)
    print(f"Remainder at receiver: {rem}")
    print("No error detected" if ok else "Error detected in received data")
