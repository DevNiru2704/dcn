# Checksum Program Explanation

---

## Function Definition

```python
def checksum(data, n_bits):
```

Creates a function named `checksum`.

* `data` → list of binary words.
* `n_bits` → size of each word.

Example:

```python
data = ["10101011", "00110101"]
n_bits = 8
```

---

## Add All Data Words

```python
total = sum(int(word, 2) for word in data)
```

Converts each binary word into decimal and adds them.

Example:

```text
10101011 = 171
00110101 = 53
```

Sum:

```text
171 + 53 = 224
```

---

## Check for Carry

```python
while total >> n_bits:
```

Checks whether a carry exists beyond the specified number of bits.

For 8 bits:

```text
Maximum = 11111111 = 255
```

If value exceeds this, carry exists.

---

## Wrap Around Carry

```python
total = (total & ((1 << n_bits) - 1)) + (total >> n_bits)
```

Performs one's complement addition.

### Lower Bits

```python
total & ((1 << n_bits) - 1)
```

Keeps only the lower 8 bits.

### Carry Bits

```python
total >> n_bits
```

Extracts carry bits.

### Add Back

Carry is added to the lower bits.

This is called **wrap-around carry**.

---

## Generate Checksum

```python
checksum_value = ((1 << n_bits) - 1) - total
```

Calculates the 1's complement of the sum.

Example:

```text
11100000
```

becomes

```text
00011111
```

---

## Convert to Binary String

```python
return format(checksum_value, f'0{n_bits}b')
```

Converts checksum to binary format.

Example:

```text
31
```

becomes

```text
00011111
```

---

# Verification Function

---

## Function Definition

```python
def verify_checksum(received_data, n_bits):
```

Receiver-side verification function.

---

## Add Received Words

```python
total = sum(int(word, 2) for word in received_data)
```

Adds:

```text
Data + Checksum
```

---

## Handle Carry Again

```python
while total >> n_bits:
```

Wrap-around carry is performed exactly as before.

---

## Verify Result

```python
return total == (1 << n_bits) - 1
```

Checks whether result is:

```text
11111111
```

If yes:

```text
No Error Detected
```

Otherwise:

```text
Error Detected
```

---

## Data Initialization

```python
data = ["10101011", "00110101"]
```

Stores the binary data words.

---

## Generate Checksum

```python
checksum_value = checksum(data, 8)
```

Calls checksum function and generates checksum.

---

## Display Results

```python
print("Data Words:", data)
```

Displays original data.

---

```python
print("Generated Checksum:", checksum_value)
```

Displays checksum.

---

## Simulate Reception

```python
received_data = data + [checksum_value]
```

Appends checksum to data.

---

## Verify

```python
if verify_checksum(received_data, 8):
```

Checks whether transmission is error-free.

---

# CRC Program Explanation

---

## XOR Function

```python
def xor(a, b):
```

Creates a function for XOR operation.

---

## Empty List

```python
result = []
```

Stores XOR result.

---

## Compare Bits

```python
for i in range(1, len(b)):
```

Iterates through bits.

Starts from index 1 because the leading bit is discarded during modulo-2 division.

---

## XOR Logic

```python
if a[i] == b[i]:
    result.append('0')
else:
    result.append('1')
```

XOR rules:

```text
0 XOR 0 = 0
1 XOR 1 = 0
0 XOR 1 = 1
1 XOR 0 = 1
```

---

## Return XOR Result

```python
return ''.join(result)
```

Combines list into a string.

Example:

```text
011
```

---

# Modulo-2 Division Function

---

## Function Definition

```python
def mod2div(dividend, divisor):
```

Performs CRC division.

---

## Length of Generator

```python
pick = len(divisor)
```

Stores generator length.

Example:

```text
1011
```

Length:

```text
4
```

---

## Initial Bits

```python
tmp = dividend[0:pick]
```

Extracts first four bits.

Example:

```text
1101
```

---

## Division Loop

```python
while pick < len(dividend):
```

Processes the dividend until all bits are used.

---

## Check Leftmost Bit

```python
if tmp[0] == '1':
```

If first bit is 1:

Use generator polynomial.

---

## Perform XOR

```python
tmp = xor(divisor, tmp) + dividend[pick]
```

Equivalent to subtraction in modulo-2 arithmetic.

---

## Else Condition

```python
tmp = xor('0' * pick, tmp) + dividend[pick]
```

Uses zeros when leftmost bit is 0.

---

## Move to Next Bit

```python
pick += 1
```

Advances division process.

---

## Final XOR

```python
if tmp[0] == '1':
```

Performs one final division step.

---

## Return Remainder

```python
return tmp
```

Returns CRC remainder.

---

# Sender Function

---

## Function Definition

```python
def crc_sender(data, generator):
```

Sender-side CRC generation.

---

## Append Zeros

```python
appended_data = data + '0' * (len(generator) - 1)
```

Adds:

```text
Generator Length - 1
```

zeros.

Example:

```text
110101
```

becomes

```text
110101000
```

---

## Calculate Remainder

```python
remainder = mod2div(appended_data, generator)
```

Performs modulo-2 division.

---

## Generate Codeword

```python
codeword = data + remainder
```

Appends remainder to original data.

---

## Return Data

```python
return codeword
```

Returns transmitted frame.

---

# Receiver Function

---

## Function Definition

```python
def crc_receiver(received_data, generator):
```

Receiver-side CRC verification.

---

## Recalculate CRC

```python
remainder = mod2div(received_data, generator)
```

Performs division again.

---

## Check Remainder

```python
if int(remainder, 2) == 0:
```

Checks whether remainder is all zeros.

Example:

```text
000
```

---

## No Error

```python
return "No Error Detected"
```

Transmission successful.

---

## Error Found

```python
return "Error Detected"
```

Transmission contains error.

---

# Main Program Flow

```python
data = "110101"
generator = "1011"
```

Initial data and generator polynomial.

---

```python
transmitted_data = crc_sender(data, generator)
```

Generates CRC codeword.

---

```python
print("Original Data:", data)
```

Displays original data.

---

```python
print("Generator Polynomial:", generator)
```

Displays generator.

---

```python
print("Transmitted Data:", transmitted_data)
```

Displays transmitted frame.

---

```python
result = crc_receiver(transmitted_data, generator)
```

Verifies received frame.

---

```python
print("Receiver Status:", result)
```

Displays whether an error was detected.

---

# Viva Questions

### What is a checksum?

A value generated using binary addition and 1's complement arithmetic to detect transmission errors.

### What is CRC?

A polynomial-based error detection method that uses modulo-2 division.

### Why is CRC better than checksum?

CRC can detect a wider range of transmission errors with higher accuracy.

### What operation replaces subtraction in CRC?

XOR operation.

### What is a generator polynomial?

A predefined binary pattern used during CRC computation.

### What indicates successful CRC verification?

A remainder of all zeros at the receiver side.
