# Raspberry Pi SSH Setup Guide

## Network Configuration - 192.168.100.0/24

### Finding Your Raspberry Pi's IP Address

**Method 1: Check your router's DHCP client list**
- Log into your router's admin panel
- Look for connected devices
- Find "raspberrypi" or device with MAC address starting with: B8:27:EB, DC:A6:32, or E4:5F:01

**Method 2: Scan the network**
```bash
# Using nmap (if installed)
nmap -sn 192.168.100.0/24

# Using arp-scan (if installed)
sudo arp-scan --interface=eth0 192.168.100.0/24

# Using ping sweep
for i in {1..254}; do ping -c 1 -W 1 192.168.100.$i & done; wait
arp -a | grep 192.168.100
```

**Method 3: Connect monitor and keyboard**
- Connect display and keyboard to Raspberry Pi
- Run: `hostname -I`

### Common Raspberry Pi Default IPs
- Often assigned: `192.168.100.X` where X is typically between 100-200
- Default hostname: `raspberrypi.local` (if mDNS/Avahi is enabled)

## SSH Connection

### Default Credentials
- **Username:** `pi`
- **Password:** `raspberry` (older Raspberry Pi OS) or set during first boot (newer versions)

### SSH Command
```bash
# If you know the IP (example: 192.168.100.150)
ssh pi@192.168.100.150

# Or using hostname (if mDNS works)
ssh pi@raspberrypi.local
```

### First Time Connection
1. You'll see a fingerprint warning - type `yes` to continue
2. Enter the password when prompted
3. Consider changing the default password: `passwd`

## Configuring Your Machine's IP on 192.168.100.0

### Option 1: DHCP (Automatic)
If connected to the same network, your machine should get an IP automatically.

### Option 2: Static IP
```bash
# Example: Set static IP 192.168.100.10
# This depends on your network interface (eth0, wlan0, etc.)
sudo ip addr add 192.168.100.10/24 dev eth0
```

## Troubleshooting

### Cannot Connect to 192.168.100.0 Network
1. Verify you're physically connected to the correct network
2. Check network interface: `ifconfig` or `ip addr`
3. Ensure your machine has an IP in the 192.168.100.0/24 range

### SSH Connection Refused
- SSH may be disabled. Enable it by creating `/boot/ssh` file on the SD card
- Or use `sudo raspi-config` → Interface Options → SSH → Enable

### Permission Denied
- Verify username (usually `pi`)
- Check if password was changed from default
- Ensure SSH key permissions if using key-based auth: `chmod 600 ~/.ssh/id_rsa`

## Setup Checklist
- [ ] Find Raspberry Pi IP address
- [ ] Ensure your machine is on 192.168.100.0 network
- [ ] Test SSH connection
- [ ] Change default password
- [ ] (Optional) Set up SSH keys for passwordless login
