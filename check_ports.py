import os
import socket
from urllib.parse import urlparse

# Portas a testar
PORTAS = [5500, 5577, 8443, 8080, 4000]

# Recebe URL do ambiente
url = os.getenv("URL")

if not url:
    print("❌ Variável de ambiente URL não definida.")
    exit(1)

# Extrai o host da URL
parsed_url = urlparse(url)
host = parsed_url.hostname or url

print(f"\n🔎 Verificando portas no host: {host}\n")

def checar_porta(host, porta):
    try:
        with socket.create_connection((host, porta), timeout=2):
            return True
    except:
        return False

# Testa cada porta
for porta in PORTAS:
    status = "✅ OPEN" if checar_porta(host, porta) else "❌ CLOSED"
    print(f"Porta {porta}: {status}")
