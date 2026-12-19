from scapy.all import rdpcap, IP, TCP

SERVER_IP = "192.168.50.21"
PORT = 5000

packets = rdpcap("rhel_baseline.pcapng")

syn_count = 0
synack_count = 0
syn_requests = set()
synack_responses = set()
for packet in packets:
    if IP in packet and TCP in packet:
        ip = packet[IP]
        tcp = packet[TCP]

        if ip.dst == SERVER_IP and tcp.dport == PORT:
            if tcp.flags.S and not tcp.flags.A:
                syn_count += 1

                request = (ip.src, tcp.sport, tcp.seq)
                syn_requests.add(request)

        if ip.src == SERVER_IP and tcp.sport == PORT:
            if tcp.flags.S and tcp.flags.A:
                synack_count += 1

                request = (ip.dst, tcp.dport,
                           (tcp.ack - 1) % (2**32))

                synack_responses.add(request)

print("SYN packets:", syn_count)
print("SYN-ACK packets:", synack_count)
print("Unique SYN requests:", len(syn_requests))

print("Requests with SYN-ACK:",
      len(syn_requests & synack_responses))

print("Requests without observed SYN-ACK:",
      len(syn_requests - synack_responses))

print("Repeated SYN packets:",
      syn_count - len(syn_requests))