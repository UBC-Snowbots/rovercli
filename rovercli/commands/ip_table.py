# (name, rover-network IP, alias, ZeroTier IP on 172.30.0.x or "" if not on ZeroTier)
# Team laptops will be .100 to .150
# Team servers will be .151 to .199
# Personal laptops will be .200 to .250

# Onboard computers will be .1 to .19
# Network links will be .20 to .29
# Random onboard (PTZ) will be .30 to .39
# Control base devices will be .50 to .59
# Death ray devices will be .60 to .69
DEVICES = [
    ("Jetson", "192.168.1.5", "jet", "172.30.0.5"),
    ("Rover Onboard Computer", "192.168.1.4", "rover", "172.30.0.4"),
    ("Control Base Station", "192.168.1.50", "cbs", ""),
    ("Comms Pi", "192.168.1.51", "comms_pi", ""),
    ("Relay", "192.168.1.22", "relay", ""),
    ("Onboard Antenna", "192.168.1.21", "rv_bullet", ""),
    ("Dish", "192.168.1.20", "dish", ""),
    ("Ben's laptop", "192.168.1.201", "ben", ""),
    ("PTZ Camera", "192.168.1.88", "ptz", ""),
    ("Relay Pi", "192.168.1.52", "relay_pi", ""),
    ("Rowan's Laptop", "192.168.1.202", "rowan", ""),
]


def print_ip_table():
    print("To create an alias, run sudo nano /etc/hosts and paste the following lines:")
    print("# Rover network")
    for _, ip, alias, _ in DEVICES:
        print(f"{ip}\t{alias}")
    print("# Rover ZeroTier (172.30.0.x)")
    for _, _, alias, zt_ip in DEVICES:
        if zt_ip:
            print(f"{zt_ip}\t{alias}_zerotier")

    print(f"\n\n{'Device':<25} {'IP Address':<15} {'Alias':<10} {'ZeroTier IP':<15}")
    print("-" * 66)
    for name, ip, alias, zt_ip in DEVICES:
        print(f"{name:<25} {ip:<15} {alias:<10} {zt_ip:<15}")