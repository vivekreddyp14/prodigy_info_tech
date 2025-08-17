from scapy.all import sniff, IP, TCP, UDP

def packet_callback(packet):
   
    if IP in packet:
        ip_layer = packet[IP]
        protocol = None
        if TCP in packet:
            protocol = "TCP"
        elif UDP in packet:
            protocol = "UDP"
        
      
        print(f"Source IP: {ip_layer.src}")
        print(f"Destination IP: {ip_layer.dst}")
        if protocol:
            print(f"Protocol: {protocol}")
            print(f"Payload: {bytes(packet[protocol].payload)}")
        print("\n")


sniff(prn=packet_callback, store=0)
