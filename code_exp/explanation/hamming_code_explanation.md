# Hamming Code Concept

Hamming Code is an **error detection and error correction technique** developed by Richard Hamming.

Unlike:

* Parity → only detects errors.
* Checksum → only detects errors.
* CRC → only detects errors.

**Hamming Code can detect and correct a single-bit error.**

---

## Why Do We Need Hamming Code?

Suppose we transmit:

```text
1011
```

During transmission one bit changes:

```text
1001
```

The receiver knows an error occurred, but:

```text
Which bit changed?
```

Parity and checksum cannot determine this.

Hamming Code can identify:

```text
Error Position = 2
```

and automatically correct it.

---

# Basic Idea

Hamming Code inserts extra bits called **redundant bits (parity bits)**.

For data:

```text
1011
```

We add parity bits:

```text
P1 P2 D1 P4 D2 D3 D4
```

Final code may become:

```text
0110011
```

These parity bits help locate the exact position of an error.

---

# Step 1: Calculate Number of Redundant Bits

Formula:

2^r \ge m+r+1

Where:

* m = number of data bits
* r = number of parity bits

---

For:

```text
m = 4
```

Check values:

```text
r = 2

2² = 4
4 < 4+2+1 = 7
Not enough
```

---

```text
r = 3

2³ = 8
8 ≥ 4+3+1 = 8
Correct
```

Therefore:

```text
Number of parity bits = 3
```

---

# Step 2: Place Parity Bits

Parity bits are placed at positions that are powers of 2.

```text
Position: 1 2 3 4 5 6 7
Content : P P D P D D D
```

---

Data:

```text
1011
```

Fill data bits:

```text
Position: 1 2 3 4 5 6 7
Content : P P 1 P 0 1 1
```

---

# Step 3: Calculate Parity Bits

## P1

Checks positions:

```text
1 3 5 7
```

Bits:

```text
P1 1 0 1
```

Number of 1s:

```text
2
```

Already even.

Therefore:

```text
P1 = 0
```

---

## P2

Checks positions:

```text
2 3 6 7
```

Bits:

```text
P2 1 1 1
```

Number of 1s:

```text
3
```

Odd.

Therefore:

```text
P2 = 1
```

---

## P4

Checks positions:

```text
4 5 6 7
```

Bits:

```text
P4 0 1 1
```

Number of 1s:

```text
2
```

Even.

Therefore:

```text
P4 = 0
```

---

# Final Hamming Code

```text
0 1 1 0 0 1 1
```

or

```text
0110011
```

This is transmitted.

---

# Error During Transmission

Suppose bit 3 changes:

Original:

```text
0110011
```

Received:

```text
0100011
```

---

# Error Detection

Receiver recalculates:

```text
P1 Check
P2 Check
P4 Check
```

Results:

```text
P4 P2 P1

0 1 1
```

Binary:

```text
011
```

Decimal:

```text
3
```

Therefore:

```text
Error at Position 3
```

---

# Error Correction

Flip bit 3:

```text
0 → 1
```

Corrected code:

```text
0110011
```

Original data restored.

---

# Code Explanation

---

## Calculate Redundant Bits

```python
def calculate_redundant_bits(m):
```

Creates a function to calculate the number of parity bits required.

---

```python
r = 0
```

Initially assume no parity bits.

---

```python
while (2 ** r) < (m + r + 1):
```

Implements the formula:

2^r \ge m+r+1

---

```python
r += 1
```

Increase parity bits until formula becomes true.

---

```python
return r
```

Return required parity bits.

For:

```text
m = 4
```

Returns:

```text
r = 3
```

---

# Position Parity Bits

```python
def position_redundant_bits(data, r):
```

Places parity bits in the correct positions.

---

```python
if i == 2 ** j:
```

Checks whether current position is:

```text
1
2
4
8
16
...
```

---

If yes:

```python
res += '0'
```

Insert temporary parity bit.

---

Else:

```python
res += data[-k]
```

Insert actual data bit.

---

Result:

```text
P P 1 P 0 1 1
```

---

# Calculate Parity Values

```python
def calculate_parity_bits(arr, r):
```

Computes actual parity values.

---

```python
for i in range(r):
```

Processes:

```text
P1
P2
P4
```

one by one.

---

```python
if j & (2 ** i):
```

Checks whether position contributes to current parity bit.

Example:

For P1:

```text
1 3 5 7
```

For P2:

```text
2 3 6 7
```

For P4:

```text
4 5 6 7
```

---

```python
val ^= int(arr[-j])
```

Uses XOR to calculate parity.

XOR rules:

```text
0 XOR 0 = 0
1 XOR 1 = 0
1 XOR 0 = 1
0 XOR 1 = 1
```

---

After calculation:

```python
arr = arr[:n-(2**i)] + str(val) + arr[n-(2**i)+1:]
```

Places parity bit in its position.

---

# Detect Error

```python
def detect_error(arr, r):
```

Used on receiver side.

---

Again calculate:

```text
P1
P2
P4
```

---

```python
res += val * (10 ** i)
```

Builds binary syndrome.

Example:

```text
P4 P2 P1

0 1 1
```

becomes:

```text
011
```

---

```python
return int(str(res), 2)
```

Converts binary to decimal.

Result:

```text
011 = 3
```

Meaning:

```text
Error at Position 3
```

---

# Main Program Flow

### Sender

```python
data = "1011"
```

Original data.

---

```python
r = calculate_redundant_bits(m)
```

Find required parity bits.

---

```python
arr = position_redundant_bits(data, r)
```

Insert parity positions.

---

```python
arr = calculate_parity_bits(arr, r)
```

Generate final Hamming code.

---

### Simulate Error

```python
error_pos = 3
```

Introduce error at bit 3.

---

### Receiver

```python
correction = detect_error(received, r)
```

Find error location.

---

```python
received[-correction]
```

Access erroneous bit.

---

```python
0 → 1
or
1 → 0
```

Flip the bit.

---

Corrected code is obtained.

# Viva Questions

### What is Hamming Code?

An error detection and correction code that can detect and correct single-bit errors.

### Who invented Hamming Code?

Richard Hamming.

### What are redundant bits?

Extra parity bits added to the data for error detection and correction.

### At which positions are parity bits placed?

At positions that are powers of 2 (1, 2, 4, 8, ...).

### What formula is used to calculate parity bits?

2^r \ge m+r+1

### What is the main advantage of Hamming Code?

It can both detect and correct a single-bit error.

### Can Hamming Code correct multiple-bit errors?

No. Standard Hamming Code is designed for single-bit error correction.
