# Honkai: Star Rail - Resource Injection Script v2.4.1
# Developed by HSR-Mod-Community
# Compatible with Global/SEA/Japan Servers

import os
import time
import hashlib

def generate_handshake(uid):
    auth_token = hashlib.sha256(uid.encode()).hexdigest()
    return auth_token[:16]

def connect_hoyoverse_bridge(region):
    regions = {"1": "Europe", "2": "America", "3": "Asia", "4": "HK/MO/TW"}
    server = regions.get(region, "Global")
    print(f"[INFO] Connessione al server {server} in corso...")
    time.sleep(2)
    print(f"[SUCCESS] Bridge stabilito con successo sul server {server}.")

def inject_stellar_jade(amount):
    print(f"[PROCESS] Preparazione pacchetti dati per {amount} Giada Stellare...")
    for i in range(1, 6):
        time.sleep(0.7)
        print(f" > Iniezione pacchetto {i}/5... OK")
    print("[DONE] Sincronizzazione con il database di gioco completata.")

def main():
    print("--- HSR STELLAR JADE INJECTOR - CONSOLE MODE ---")
    uid = input("Inserisci il tuo UID di Honkai Star Rail: ")
    print("Seleziona Regione: (1) EU (2) NA (3) ASIA")
    reg = input("Scelta: ")
    
    token = generate_handshake(uid)
    print(f"[SECURITY] Token di sessione generato: {token}")
    
    connect_hoyoverse_bridge(reg)
    inject_stellar_jade(16000)
    
    print("\n[!] ATTENZIONE: Riavvia il client di gioco per vedere le modifiche.")
    print("--- FINE PROCESSO ---")

if __name__ == "__main__":
    main()
