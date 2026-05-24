# Part A : 1D Parity Implementation

def part_a_1d_parity():
    print("Part A : 1D Parity Implementation")

    data = input("Enter a binary string: ")

    ones_count = data.count('1')
    parity_bit = '0' if ones_count % 2 == 0 else '1'

    print(f"Number of 1s in data: {ones_count}")
    print(f"Generated Parity Bit (Even): {parity_bit}")

    transmitted_data = data + parity_bit

    print(f"Transmitted Data (Data + Parity): {transmitted_data}")

    print("\n--- Simulating Transmission ---")

    flip_choice = input(
        "Do you want to manually flip a bit to introduce an error? (y/n): "
    )

    received_data = transmitted_data

    if flip_choice.lower() == 'y':
        index = int(
            input(
                f"Enter bit index to flip (0 to {len(transmitted_data)-1}): "
            )
        )

        temp_list = list(received_data)

        temp_list[index] = (
            '1' if temp_list[index] == '0' else '0'
        )

        received_data = "".join(temp_list)

    print("Received Data :", received_data)

    if received_data.count('1') % 2 != 0:
        print("Result : ERROR Detected!")
    else:
        print("Result : No ERROR Detected.")


# Part B : 2D Parity Implementation

def part_b_2d_parity():

    print("\nPart B : 2D Parity Implementation")

    matrix = [
        ['1', '1', '0', '1'],
        ['0', '1', '0', '1'],
        ['1', '1', '0', '0'],
        ['0', '0', '1', '1']
    ]

    print("Original 4x4 Data Block:")

    for row in matrix:
        print(" ".join(row))

    row_parities = []

    for row in matrix:
        parity = '0' if row.count('1') % 2 == 0 else '1'
        row_parities.append(parity)

    col_parities = []

    for col_idx in range(4):
        col_bits = [
            matrix[row_idx][col_idx]
            for row_idx in range(4)
        ]

        parity = (
            '0' if col_bits.count('1') % 2 == 0 else '1'
        )

        col_parities.append(parity)

    print("\nGenerated Row Parities :", row_parities)
    print("Generated Column Parities :", col_parities)

    print("\n--- Simulating Transmission ---")
    print("Introducing a single bit error at Row 1, Column 2")

    matrix[1][2] = (
        '1' if matrix[1][2] == '0' else '0'
    )

    print("Received Data Block:")

    for row in matrix:
        print(" ".join(row))

    error_row = -1
    error_col = -1

    for i, row in enumerate(matrix):

        expected_parity = (
            '0' if row.count('1') % 2 == 0 else '1'
        )

        if expected_parity != row_parities[i]:
            error_row = i

    for j in range(4):

        col_bits = [
            matrix[i][j]
            for i in range(4)
        ]

        expected_parity = (
            '0' if col_bits.count('1') % 2 == 0 else '1'
        )

        if expected_parity != col_parities[j]:
            error_col = j

    if error_row != -1 and error_col != -1:
        print(
            f"\nResult : Error Detected at "
            f"Row {error_row}, Column {error_col}"
        )
    else:
        print("\nResult : No Error Detected")


if __name__ == "__main__":
    part_a_1d_parity()
    part_b_2d_parity()