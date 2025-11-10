import math
import sys

if len(sys.argv) != 3:
    print("Usage: python Subnet_demo.py <IP_Address> <Number_of_Subnets>")
    sys.exit(1)

ip = sys.argv[1]
n = int(sys.argv[2])

first_octet = int(ip.split('.')[0])
if first_octet < 128:
    default_mask = 8
elif first_octet < 192:
    default_mask = 16
else:
    default_mask = 24

bits_needed = math.ceil(math.log2(n))
new_mask = default_mask + bits_needed
hosts = 2 ** (32 - new_mask) - 2

print(f"\nDefault Mask: /{default_mask}")
print(f"New Subnet Mask: /{new_mask}")
print(f"Number of hosts per subnet: {hosts}")
