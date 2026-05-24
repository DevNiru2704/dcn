# Concept First: What is Parity?

Parity is a simple error detection technique used in data communication.

Suppose we want to send:

```text
1011001
```

Count the number of 1s:

```text
1 + 0 + 1 + 1 + 0 + 0 + 1 = 4 ones
```

### Even Parity

The total number of 1s should be even.

Since 4 is already even:

```text
Parity Bit = 0
```

Transmitted data:

```text
10110010
```

### Odd Parity

The total number of 1s should be odd.

Since 4 is even:

```text
Parity Bit = 1
```

Transmitted data:

```text
10110011
```

If a bit changes during transmission, the receiver can detect that an error occurred.

---

# 1D Parity Concept

In 1D parity, we add only one parity bit at the end of the data.

Example:

```text
Data = 1011
```

Number of 1s:

```text
3
```

For even parity:

```text
Parity Bit = 1
```

Transmitted:

```text
10111
```

Suppose transmission error occurs:

```text
10101
```

Now count 1s:

```text
3
```

Odd number of 1s

Expected:

```text
Even
```

Therefore:

```text
Error Detected
```

### Limitation

1D parity can only tell:

```text
An error exists
```

It cannot tell:

```text
Which bit is wrong
```

---

# 2D Parity Concept

Data is arranged in rows and columns.

Example:

```text
1 1 0 1
0 1 0 1
1 1 0 0
0 0 1 1
```

Generate parity for:

* Each row
* Each column

Example:

```text
Row Parities
------------
1101 → 1
0101 → 0
1100 → 0
0011 → 0
```

Column Parities:

```text
1010 → 0
1110 → 1
0001 → 1
1101 → 1
```

Now suppose one bit changes:

```text
1 1 0 1
0 1 1 1
1 1 0 0
0 0 1 1
```

The parity of:

```text
Row 2
Column 3
```

becomes incorrect.

Therefore:

```text
Error Location = Row 2, Column 3
```

Unlike 1D parity:

```text
2D parity detects AND locates the error.
```

---

# Part A Explanation (1D Parity)

## Function Definition

```python
def part_a_1d_parity():
```

Creates a function named `part_a_1d_parity`.

---

## Display Heading

```python
print("Part A : 1D Parity Implementation")
```

Prints title.

---

## Taking Input

```python
data = input("Enter a binary string: ")
```

Example:

```text
1011
```

stored in variable `data`.

---

## Count Number of Ones

```python
ones_count = data.count('1')
```

Example:

```text
1011
```

contains:

```text
3 ones
```

So:

```python
ones_count = 3
```

---

## Generate Even Parity Bit

```python
parity_bit = '0' if ones_count % 2 == 0 else '1'
```

If number of 1s is already even:

```python
parity_bit = '0'
```

Otherwise:

```python
parity_bit = '1'
```

For:

```text
1011
```

Count = 3

So:

```python
parity_bit = '1'
```

---

## Display Information

```python
print(f"Number of 1s in data: {ones_count}")
```

Prints count of 1s.

---

```python
print(f"Generated Parity Bit (Even): {parity_bit}")
```

Prints parity bit.

---

## Create Transmitted Data

```python
transmitted_data = data + parity_bit
```

Example:

```text
1011 + 1
```

becomes:

```text
10111
```

---

## Display Transmitted Data

```python
print(f"Transmitted Data (Data + Parity): {transmitted_data}")
```

Output:

```text
10111
```

---

## Ask User Whether Error Should Be Introduced

```python
flip_choice = input(...)
```

Example:

```text
y
```

means introduce error.

---

## Initially Assume Correct Reception

```python
received_data = transmitted_data
```

Receiver gets original data.

---

## Error Injection

```python
if flip_choice.lower() == 'y':
```

Checks whether user wants error.

---

```python
index = int(input(...))
```

User chooses bit position.

Example:

```text
2
```

---

```python
temp_list = list(received_data)
```

Converts string into list.

Example:

```python
['1','0','1','1','1']
```

---

## Flip Bit

```python
temp_list[index] = '1' if temp_list[index] == '0' else '0'
```

If bit is:

```text
0
```

change to:

```text
1
```

Otherwise:

```text
1 → 0
```

---

## Recreate String

```python
received_data = "".join(temp_list)
```

Converts list back to string.

---

## Error Detection

```python
if received_data.count('1') % 2 != 0:
```

Count number of 1s.

If parity becomes odd:

```text
Error Detected
```

Otherwise:

```text
No Error
```

---

# Part B Explanation (2D Parity)

## Create Data Matrix

```python
matrix = [
 ['1','1','0','1'],
 ['0','1','0','1'],
 ['1','1','0','0'],
 ['0','0','1','1']
]
```

Stores 4×4 data block.

---

## Display Matrix

```python
for row in matrix:
    print(" ".join(row))
```

Prints each row.

---

## Generate Row Parities

```python
row_parities = []
```

Stores parity of each row.

---

```python
for row in matrix:
```

Processes rows one by one.

---

```python
parity = '0' if row.count('1') % 2 == 0 else '1'
```

Calculates even parity.

---

```python
row_parities.append(parity)
```

Stores parity.

Example:

```python
['1','0','0','0']
```

---

## Generate Column Parities

```python
col_parities = []
```

Stores column parity bits.

---

```python
for col_idx in range(4):
```

Visits each column.

---

```python
col_bits = [
 matrix[row_idx][col_idx]
 for row_idx in range(4)
]
```

Extracts one complete column.

Example:

```text
1
0
1
0
```

---

```python
parity = '0' if col_bits.count('1') % 2 == 0 else '1'
```

Computes parity.

---

```python
col_parities.append(parity)
```

Stores parity.

---

## Introduce Error

```python
matrix[1][2] = '1' if matrix[1][2] == '0' else '0'
```

Changes one bit intentionally.

Example:

```text
0 → 1
```

---

## Error Detection Variables

```python
error_row = -1
error_col = -1
```

Initially assume:

```text
No Error
```

---

## Find Error Row

```python
for i, row in enumerate(matrix):
```

Checks every row.

---

```python
if expected_parity != row_parities[i]:
```

If parity mismatches:

```python
error_row = i
```

Store row number.

---

## Find Error Column

```python
for j in range(4):
```

Checks every column.

---

```python
if expected_parity != col_parities[j]:
```

If parity mismatch occurs:

```python
error_col = j
```

Store column number.

---

## Display Error Location

```python
if error_row != -1 and error_col != -1:
```

If mismatch found:

```python
print(
f"Error Detected at Row {error_row}, Column {error_col}"
)
```

Example:

```text
Error Detected at Row 1, Column 2
```

---

# Viva Questions

### Why do we use parity bits?

To detect errors during data transmission.

### What is even parity?

The total number of 1s, including the parity bit, must be even.

### What is odd parity?

The total number of 1s, including the parity bit, must be odd.

### Advantage of 2D parity over 1D parity?

2D parity can locate the position of a single-bit error, while 1D parity can only detect that an error exists.

### Can 1D parity correct errors?

No.

### Can 2D parity correct a single-bit error?

Yes, because the error location can be identified using row and column parity mismatches.
