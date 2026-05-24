# Go-Back-N ARQ Simulation

def go_back_n():
    total_frames = int(input("Enter number of frames: "))
    window_size = int(input("Enter window size: "))

    sender = 0

    while sender < total_frames:

        print("\nCurrent Window:")

        for i in range(sender,
                       min(sender + window_size,
                           total_frames)):
            print(f"Frame {i} sent")

        ack = int(input(
            f"Enter last correctly received frame (-1 for timeout): "
        ))

        if ack == -1:
            print("Timeout Occurred")
            print(f"Retransmitting from Frame {sender}")

        else:
            sender = ack + 1
            print(f"ACK {ack} received")

    print("\nAll Frames Successfully Transmitted")


go_back_n()