#!/usr/bin/env python3
import paramiko
import sys
import os
from getpass import getpass

def connect_ssh(hostname, username, key_path=None, password=None):
    """Establish SSH connection to remote server"""
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())

    try:
        if key_path and os.path.exists(key_path):
            print(f"Connecting to {username}@{hostname} using key: {key_path}")
            client.connect(hostname, username=username, key_filename=key_path)
        elif password:
            print(f"Connecting to {username}@{hostname} using password")
            client.connect(hostname, username=username, password=password)
        else:
            print(f"Connecting to {username}@{hostname} (trying default authentication)")
            client.connect(hostname, username=username)

        print("✓ Connected successfully!")

        # Open interactive shell
        channel = client.invoke_shell()
        channel.settimeout(0.0)

        print("\n--- SSH Session Started ---")
        print("Type 'exit' to close connection\n")

        import select
        while True:
            # Check if there's data to read from remote
            if channel.recv_ready():
                data = channel.recv(4096).decode('utf-8', errors='replace')
                sys.stdout.write(data)
                sys.stdout.flush()

            # Check if there's input from user
            if sys.stdin in select.select([sys.stdin], [], [], 0)[0]:
                command = sys.stdin.readline()
                if command.strip().lower() == 'exit':
                    break
                channel.send(command)

        channel.close()

    except paramiko.AuthenticationException:
        print("✗ Authentication failed!")
        return False
    except paramiko.SSHException as e:
        print(f"✗ SSH error: {e}")
        return False
    except Exception as e:
        print(f"✗ Error: {e}")
        return False
    finally:
        client.close()
        print("\n--- SSH Session Closed ---")

    return True

if __name__ == "__main__":
    hostname = "192.168.100.236"
    username = "ms22"
    key_name = "mac-2-pi"

    # Try to find the key in common locations
    key_paths = [
        f"./{key_name}",
        f"./{key_name}.pem",
        f"~/.ssh/{key_name}",
        f"~/.ssh/{key_name}.pem",
    ]

    key_path = None
    for path in key_paths:
        expanded_path = os.path.expanduser(path)
        if os.path.exists(expanded_path):
            key_path = expanded_path
            break

    if key_path:
        connect_ssh(hostname, username, key_path=key_path)
    else:
        print(f"SSH key '{key_name}' not found in common locations.")
        print("Trying password authentication...")
        password = getpass("Password: ")
        connect_ssh(hostname, username, password=password)
