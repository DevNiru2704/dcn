def checksum(data, n_bits):
    total = sum(int(word, 2) for word in data)

    while total >> n_bits:
        total = (total & ((1 << n_bits) - 1)) + (total >> n_bits)

    checksum_value = ((1 << n_bits) - 1) - total
    return format(checksum_value, f'0{n_bits}b')


def verify_checksum(received_data, n_bits):
    total = sum(int(word, 2) for word in received_data)

    while total >> n_bits:
        total = (total & ((1 << n_bits) - 1)) + (total >> n_bits)

    return total == (1 << n_bits) - 1


data = ["10101011", "00110101"]

checksum_value = checksum(data, 8)

print("Data Words:", data)
print("Generated Checksum:", checksum_value)

received_data = data + [checksum_value]

if verify_checksum(received_data, 8):
    print("No Error Detected")
else:
    print("Error Detected")