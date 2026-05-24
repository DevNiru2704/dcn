def calculate_redundant_bits(m):
    r = 0
    while (2 ** r) < (m + r + 1):
        r += 1
    return r


def position_redundant_bits(data, r):
    j = 0
    k = 1
    m = len(data)
    res = ''

    for i in range(1, m + r + 1):
        if i == 2 ** j:
            res += '0'
            j += 1
        else:
            res += data[-k]
            k += 1

    return res[::-1]


def calculate_parity_bits(arr, r):
    n = len(arr)

    for i in range(r):
        val = 0

        for j in range(1, n + 1):

            if j & (2 ** i):
                val ^= int(arr[-j])

        arr = (
            arr[:n - (2 ** i)]
            + str(val)
            + arr[n - (2 ** i) + 1:]
        )

    return arr


def detect_error(arr, r):
    n = len(arr)
    res = 0

    for i in range(r):
        val = 0

        for j in range(1, n + 1):

            if j & (2 ** i):
                val ^= int(arr[-j])

        res += val * (10 ** i)

    return int(str(res), 2)


# Sender Side

data = "1011"

m = len(data)

r = calculate_redundant_bits(m)

arr = position_redundant_bits(data, r)

arr = calculate_parity_bits(arr, r)

print("Generated Hamming Code :", arr)


# Simulate Error

error_pos = 3

arr_list = list(arr)

arr_list[-error_pos] = (
    '1'
    if arr_list[-error_pos] == '0'
    else '0'
)

received = ''.join(arr_list)

print("Received Code :", received)


# Receiver Side

correction = detect_error(received, r)

print("Error Position :", correction)

if correction != 0:
    received = list(received)

    received[-correction] = (
        '1'
        if received[-correction] == '0'
        else '0'
    )

    corrected = ''.join(received)

    print("Corrected Code :", corrected)
else:
    print("No Error Detected")