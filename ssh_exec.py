#!/usr/bin/env python3
"""
Simple SSH command executor for remote server
Usage: python3 ssh_exec.py "command to execute"
"""
import paramiko
import sys
import os

def execute_remote_command(hostname, username, command, key_path=None, password=None):
    """Execute a command on remote server via SSH"""
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())

    try:
        # Connect
        if key_path and os.path.exists(key_path):
            print(f"Connecting to {username}@{hostname} using key...")
            client.connect(hostname, username=username, key_filename=key_path, timeout=10)
        elif password:
            print(f"Connecting to {username}@{hostname} using password...")
            client.connect(hostname, username=username, password=password, timeout=10)
        else:
            print(f"Connecting to {username}@{hostname}...")
            client.connect(hostname, username=username, timeout=10)

        print("✓ Connected!")

        # Execute command
        print(f"Executing: {command}")
        stdin, stdout, stderr = client.exec_command(command)

        # Get output
        output = stdout.read().decode('utf-8')
        error = stderr.read().decode('utf-8')
        exit_code = stdout.channel.recv_exit_status()

        if output:
            print("\n--- Output ---")
            print(output)

        if error:
            print("\n--- Errors ---")
            print(error)

        print(f"\n--- Exit Code: {exit_code} ---")

        return exit_code == 0

    except paramiko.AuthenticationException:
        print("✗ Authentication failed! Check your credentials.")
        return False
    except paramiko.SSHException as e:
        print(f"✗ SSH error: {e}")
        return False
    except TimeoutError:
        print(f"✗ Connection timeout - cannot reach {hostname}")
        return False
    except Exception as e:
        print(f"✗ Error: {e}")
        return False
    finally:
        client.close()

if __name__ == "__main__":
    hostname = "192.168.100.236"
    username = "ms22"
    key_name = "mac-2-pi"

    # Get command from arguments or use default
    command = sys.argv[1] if len(sys.argv) > 1 else "uname -a && pwd && ls -la"

    # Try to find the key
    key_paths = [
        f"./{key_name}",
        f"./{key_name}.pem",
        f"./{key_name}.ppk",
        os.path.expanduser(f"~/.ssh/{key_name}"),
        os.path.expanduser(f"~/.ssh/{key_name}.pem"),
    ]

    key_path = None
    for path in key_paths:
        if os.path.exists(path):
            key_path = path
            print(f"Found SSH key: {path}")
            break

    if not key_path:
        print(f"Warning: SSH key '{key_name}' not found.")
        print("Attempting connection without key (will likely fail)...")

    execute_remote_command(hostname, username, command, key_path=key_path)
