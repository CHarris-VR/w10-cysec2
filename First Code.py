# Week 4: Loops and Iteration
# Goal: Identify internal vs external IP addresses

#Our intial Table
ip_addresses = [
    "192.168.1.25",
    "10.0.0.8",
    "172.16.5.14",
    "8.8.8.8",
    "172.15.3.2"
]

#Starting numbers for index, internal, and external
index = 0
internal_count = 0
external_count = 0

#Adding Challenge 2 tables
internal_ips = []
external_ips = []

while index < len(ip_addresses):
    ip = ip_addresses[index]

    if ip.startswith("192.168."):
        zone = "Private (Class C)"
        internal_count += 1
        internal_ips.append(ip)

    elif ip.startswith("10."):
        zone = "Private (Class A)"
        internal_count +=1
        internal_ips.append(ip)

    elif ip.startswith(("172.16.", "172.17." , "172.31.") ):
        zone = "Private (Class B)"
        internal_count += 1
        internal_ips.append(ip)

    else:
        zone = "Public"
        external_count += 1
        external_ips.append(ip)


    print(f"{ip} → {zone}")

    # Adds an index count and also adds the count for internal and external 
    index += 1

# Prints totals After the loop

print("\nSummary")
print(f"Internal:   {internal_count}")
print(f"External:   {external_count}")

# Prints the internal and External Ips
print("\nInternal Ips:")
print(internal_ips)

print("\nExternal Ips:")
print(external_ips)