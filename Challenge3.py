# Challenge 3 and added something for my own records to make the program make more sense for user input


#Starting numbers for internal, and external, invalid

internal_count = 0
external_count = 0
invalid_count = 0

#Adding Challenge 2 tables
internal_ips = []
external_ips = []

# Added a catch for invalid ips 
invalid_ips = []

# This is for input for the user

while True:
    ip = input("Enter an IP (or 'done' to finish): ")
    if ip.lower() == "done":
        break
    
    # Adding parts variable for parts
    parts = ip.split(".")

    #Validate IPv4
    if len(parts) != 4 or not all(p.isdigit()and 0 <= int(p) <= 255 for p in parts):
        zone = "Invalid Ip!"
        invalid_count += 1
        invalid_ips.append(ip)

        # Prevents an error from happening and continues with the system until user is done.
        print(f"{ip} → {zone}")
        continue
        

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


# Prints totals After the loop

print("\nSummary")
print(f"Internal:   {internal_count}")
print(f"External:   {external_count}")
print(f"Invalid: {invalid_count} ")

# Prints the internal and External Ips
print("\nInternal Ips:")
print(internal_ips)

print("\nExternal Ips:")
print(external_ips)

# Prints the invalid attempts
print("\nInvalid Inputs:")
print(invalid_ips)