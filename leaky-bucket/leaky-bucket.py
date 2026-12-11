# Congestion control using the Leaky Bucket algorithm


def leaky_bucket(bucket_size, output_rate, packets):
    stored = 0
    print(f"{'Time':<6}{'Incoming':<10}{'Accepted':<10}{'Dropped':<9}{'Sent':<6}{'In Bucket':<10}")
    print("-" * 51)
    t = 0
    queue = list(packets)
    while queue or stored > 0:
        incoming = queue.pop(0) if queue else 0
        dropped = 0
        if stored + incoming > bucket_size:
            dropped = stored + incoming - bucket_size
            accepted = incoming - dropped
        else:
            accepted = incoming
        stored += accepted
        sent = min(stored, output_rate)
        stored -= sent
        t += 1
        print(f"{t:<6}{incoming:<10}{accepted:<10}{dropped:<9}{sent:<6}{stored:<10}")


if __name__ == "__main__":
    bucket_size = int(input("Enter bucket size: "))
    output_rate = int(input("Enter output rate: "))
    n = int(input("Enter number of packets: "))
    packets = [int(input(f"Enter size of packet {i + 1}: ")) for i in range(n)]
    print()
    leaky_bucket(bucket_size, output_rate, packets)
