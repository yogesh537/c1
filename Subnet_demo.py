import ipaddress

# Input IP
ip = input("Enter IP address (e.g., 192.168.1.0): ")

# Split octets
octets = ip.split('.')
first_octet = int(octets[0])

# Determine Class
if 1 <= first_octet <= 126:
    ip_class = 'A'
elif 128 <= first_octet <= 191:
    ip_class = 'B'
elif 192 <= first_octet <= 223:
    ip_class = 'C'
elif 224 <= first_octet <= 239:
    ip_class = 'D (Multicast)'
else:
    ip_class = 'E (Experimental)'

print("\nIP Class:", ip_class)
print("Binary Representation:")
for o in octets:
    print(format(int(o), '08b'), end=' ')
print("\n")

# Subnet generation using ipaddress module
network = ipaddress.ip_network(ip + '/24', strict=False)
print("Subnet Generator (first 5 subnets):")
for i, subnet in enumerate(network.subnets(prefixlen_diff=2)):
    print(subnet)
    if i == 4:
        break
