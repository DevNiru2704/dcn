# Go-Back-N ARQ Concept

**Go-Back-N ARQ (Automatic Repeat reQuest)** is a sliding window protocol used for reliable data transmission.

In Stop-and-Wait ARQ, the sender sends one frame and waits for an acknowledgment.

In Go-Back-N:

* Multiple frames can be sent at a time.
* The sender does not wait after every frame.
* Frames are sent within a sender window.
* If a frame is lost, the sender retransmits that frame and all subsequent frames.

---

## Example

Suppose:

```text
Window Size = 4
Frames = 0,1,2,3,4,5,6,7
```

Sender transmits:

```text
0 1 2 3
```

Assume Frame 2 is lost.

Receiver receives:

```text
0 1
```

Receiver sends:

```text
ACK 1
```

Frames 3 and onward are discarded because Frame 2 was missing.

After timeout:

Sender retransmits:

```text
2 3
```

Thus the sender "goes back" to Frame 2.

---

# Code Explanation

---

## Function Definition

```python
def go_back_n():
```

Creates a function named `go_back_n()` which performs the Go-Back-N simulation.

---

## Input Number of Frames

```python
total_frames = int(input("Enter number of frames: "))
```

Accepts the total number of frames to be transmitted.

Example:

```text
8
```

means:

```text
Frame 0
Frame 1
Frame 2
Frame 3
Frame 4
Frame 5
Frame 6
Frame 7
```

---

## Input Window Size

```python
window_size = int(input("Enter window size: "))
```

Accepts sender window size.

Example:

```text
4
```

The sender can transmit 4 frames before waiting for ACKs.

---

## Initialize Sender Pointer

```python
sender = 0
```

Represents the first frame in the current sender window.

Initially:

```text
sender = 0
```

meaning transmission starts from Frame 0.

---

## Main Loop

```python
while sender < total_frames:
```

Runs until all frames are transmitted successfully.

Example:

```text
sender = 0
total_frames = 8
```

Condition:

```text
0 < 8
```

True.

---

## Display Current Window

```python
print("\nCurrent Window:")
```

Prints the current transmission window.

---

## Send Frames

```python
for i in range(sender,
               min(sender + window_size,
                   total_frames)):
```

Determines which frames can be sent.

Example:

```text
sender = 0
window_size = 4
```

becomes:

```text
range(0,4)
```

Frames:

```text
0 1 2 3
```

---

## Print Sent Frames

```python
print(f"Frame {i} sent")
```

Displays transmitted frames.

Output:

```text
Frame 0 sent
Frame 1 sent
Frame 2 sent
Frame 3 sent
```

---

## Receive ACK

```python
ack = int(input(
    "Enter last correctly received frame (-1 for timeout): "
))
```

Simulates receiver acknowledgment.

Examples:

```text
2
```

means:

```text
Frames 0,1,2 received correctly.
```

---

or

```text
-1
```

means:

```text
Timeout occurred.
```

---

## Check Timeout

```python
if ack == -1:
```

Determines whether a timeout has occurred.

---

## Timeout Message

```python
print("Timeout Occurred")
```

Displays timeout notification.

---

## Retransmission

```python
print(f"Retransmitting from Frame {sender}")
```

Since no valid ACK was received, sender retransmits starting from the current sender position.

Example:

```text
sender = 3
```

Output:

```text
Retransmitting from Frame 3
```

This is the core idea of Go-Back-N.

---

## ACK Received

```python
else:
```

Executes when receiver sends an ACK.

---

## Slide Window

```python
sender = ack + 1
```

Moves sender window forward.

Example:

```text
ACK = 2
```

means:

```text
Frames 0,1,2 delivered successfully.
```

Next frame:

```text
3
```

So:

```python
sender = 3
```

---

## Display ACK

```python
print(f"ACK {ack} received")
```

Shows acknowledgment number.

Example:

```text
ACK 2 received
```

---

## Completion Message

```python
print("\nAll Frames Successfully Transmitted")
```

Executed when:

```text
sender >= total_frames
```

meaning every frame has been acknowledged.

---

## Function Call

```python
go_back_n()
```

Starts execution of the program.

Without this statement, the function would only be defined and never executed.

---

# Dry Run Example

Input:

```text
Frames = 8
Window Size = 4
```

---

### First Window

```text
Frame 0 sent
Frame 1 sent
Frame 2 sent
Frame 3 sent
```

User enters:

```text
2
```

Output:

```text
ACK 2 received
```

Window shifts to:

```text
3 4 5 6
```

---

### Second Window

```text
Frame 3 sent
Frame 4 sent
Frame 5 sent
Frame 6 sent
```

User enters:

```text
-1
```

Output:

```text
Timeout Occurred
Retransmitting from Frame 3
```

Sender retransmits:

```text
3 4 5 6
```

---

### Third Attempt

User enters:

```text
6
```

Output:

```text
ACK 6 received
```

Window shifts to:

```text
7
```

---

### Final Window

```text
Frame 7 sent
```

User enters:

```text
7
```

Output:

```text
ACK 7 received

All Frames Successfully Transmitted
```

# Viva Questions

### What is Go-Back-N ARQ?

A sliding window protocol used for reliable data transmission.

### What is the sender window?

The set of frames that can be transmitted without waiting for acknowledgments.

### What is the receiver window size?

1.

### What happens when a frame is lost?

The receiver discards that frame and all subsequent frames.

### What happens after timeout?

The sender retransmits the lost frame and all following frames.

### Why is it called Go-Back-N?

Because the sender goes back to the erroneous frame and retransmits N frames from that point onward.

### What is the advantage over Stop-and-Wait?

Multiple frames can be sent before receiving acknowledgments, improving channel utilization and throughput.
