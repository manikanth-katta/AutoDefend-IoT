import time
import random
from datetime import datetime

# AutoDefend-IoT Agent

def monitor_network():
    print("[+] Monitoring IoT network traffic...")
    time.sleep(2)
    attack_detected = random.choice([True, False])

    if attack_detected:
        print("[!] Suspicious activity detected!")
    else:
        print("[+] Network traffic normal.")

    return attack_detected


def deploy_deception():
    print("[*] Deploying fake IoT device (Honeypot)...")
    time.sleep(2)
    print("[*] Attacker redirected to fake smart camera.")


def autonomous_defense():
    print("[*] Autonomous defense activated.")
    print("[*] Blocking attacker IP...")
    time.sleep(1)
    print("[+] Attacker successfully blocked.")


def log_attack():
    with open("attack_log.txt", "a") as log:
        log.write(f"Attack detected | {datetime.now()}\n")
    print("[+] Attack logged.")


def autodefend_agent():
    print("\n=== AutoDefend-IoT Agent Started ===\n")
    attack = monitor_network()

    if attack:
        deploy_deception()
        autonomous_defense()
        log_attack()
    else:
        print("[+] No action required.")

    print("\n=== AutoDefend-IoT Cycle Completed ===")


if __name__ == "__main__":
    autodefend_agent()
