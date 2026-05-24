def xor(a, b):
    result = []

    for i in range(1, len(b)):
        if a[i] == b[i]:
            result.append('0')
        else:
            result.append('1')

    return ''.join(result)


def mod2div(dividend, divisor):
    pick = len(divisor)
    tmp = dividend[0:pick]

    while pick < len(dividend):

        if tmp[0] == '1':
            tmp = xor(divisor, tmp) + dividend[pick]
        else:
            tmp = xor('0' * pick, tmp) + dividend[pick]

        pick += 1

    if tmp[0] == '1':
        tmp = xor(divisor, tmp)
    else:
        tmp = xor('0' * pick, tmp)

    return tmp


def crc_sender(data, generator):
    appended_data = data + '0' * (len(generator) - 1)

    remainder = mod2div(appended_data, generator)

    codeword = data + remainder

    return codeword


def crc_receiver(received_data, generator):
    remainder = mod2div(received_data, generator)

    if int(remainder, 2) == 0:
        return "No Error Detected"
    else:
        return "Error Detected"


data = "110101"
generator = "1011"

transmitted_data = crc_sender(data, generator)

print("Original Data:", data)
print("Generator Polynomial:", generator)
print("Transmitted Data:", transmitted_data)

result = crc_receiver(transmitted_data, generator)

print("Receiver Status:", result)