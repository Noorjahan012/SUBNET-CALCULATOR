import ipaddress

while True:                      # keep asking again and again
    text = input("Enter IP/prefix (or exit): ").strip()

    if text.lower() == "exit":   # stop the program
        break

    if "/" not in text:
        print("Please add a prefix, like 192.168.1.10/26")
        continue                 # ask again

    try:
        net = ipaddress.IPv4Network(text, strict=False)
    except ValueError:           # wrong input
        print("Invalid address, try again.")
        continue

    if net.prefixlen < 1 or net.prefixlen > 30:
        print("Use a prefix from 1 to 30.")
        continue

    print("Network address :", net.network_address)
    print("Broadcast       :", net.broadcast_address)
    print("Subnet mask     :", net.netmask)
    print("First host      :", net[1])    # second address in the block
    print("Last host       :", net[-2])   # second from the end
    print("Usable hosts    :", net.num_addresses - 2)