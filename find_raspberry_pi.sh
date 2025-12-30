#!/bin/bash

echo "=== Raspberry Pi Network Discovery Script ==="
echo ""

# Check if we have network access
echo "Your current IP addresses:"
hostname -I 2>/dev/null || echo "Could not determine IP"
echo ""

# Try to ping common Raspberry Pi addresses
echo "Scanning for Raspberry Pi on 192.168.100.0/24 network..."
echo "This will try common IP addresses..."
echo ""

found=0

# Check common Raspberry Pi default IPs
for ip in 192.168.100.{1,2,10,50,100,101,150,200,254}; do
    if timeout 1 ping -c 1 -W 1 $ip &>/dev/null; then
        echo "✓ Found active host at: $ip"

        # Try SSH to see if it's a Raspberry Pi
        timeout 2 ssh -o ConnectTimeout=1 -o StrictHostKeyChecking=no pi@$ip "echo 'Raspberry Pi found!'" 2>/dev/null
        if [ $? -eq 0 ]; then
            echo "  → This is a Raspberry Pi! You can connect with: ssh pi@$ip"
            found=1
        fi
    fi
done

if [ $found -eq 0 ]; then
    echo ""
    echo "No Raspberry Pi found on common addresses."
    echo "Trying full network scan (this may take a while)..."
    echo ""

    for i in {1..254}; do
        ip="192.168.100.$i"
        timeout 0.3 ping -c 1 -W 1 $ip &>/dev/null && echo "Active: $ip" &
    done
    wait
fi

echo ""
echo "=== Manual Connection Instructions ==="
echo "If you know your Raspberry Pi's IP, connect with:"
echo "  ssh pi@192.168.100.XXX"
echo ""
echo "Default password is usually 'raspberry' (or set during first boot)"
echo ""
echo "To find the IP manually:"
echo "1. Connect a monitor to your Raspberry Pi"
echo "2. Run: hostname -I"
echo "3. Or check your router's DHCP client list"
