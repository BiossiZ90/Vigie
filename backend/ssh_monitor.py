#!/usr/bin/env python3

import re
from datetime import datetime

log_file = "/var/log/auth.log"
alert_log = "logs/ssh-alerts.log"

pattern = re.compile(r"Failed password for.*from (\d+\.\d+\.\d+\.\d+)")

def analyser_log():
    with open(log_file, "r") as f:
        lignes = f.readlines()

    suspects = {}
    for ligne in lignes:
        match = pattern.search(ligne)
        if match:
            ip = match.group(1)
            suspects[ip] = suspects.get(ip, 0) + 1

    return suspects

def enregistrer_alerte(suspects):
    with open(alert_log, "a") as f:
        for ip, count in suspects.items():
            if count >= 5:
                f.write(f"[{datetime.now()}] Alerte : {ip} a échoué {count} fois\n")

if __name__ == "__main__":
    suspects = analyser_log()
    enregistrer_alerte(suspects)
    print("Analyse terminée.")
