import pathlib, time, requests

GW = "http://localhost:8081"
ENV = dict(l.strip().split("=", 1) for l in open(".env") if "=" in l and not l.startswith("#"))

def login(u, p):
    r = requests.post(f"{GW}/api/auth/login", json={"usuario": u, "contrasena": p}, timeout=10)
    r.raise_for_status()
    return r.json()["access_token"]

t_admin = login("admin", ENV["ADMIN_PASSWORD"])
t_vend = login("vendedor", "vende-2026-seguro")

# Venta de control (llena la caché)
r0 = requests.post(f"{GW}/api/ventas", headers={"Authorization": f"Bearer {t_vend}"},
                   json={"cliente_id": 1, "producto_id": 1, "cantidad": 1}, timeout=10)
print(f"Venta previa: {r0.status_code}")

# Revocar y medir
inicio = time.time()
rev = requests.delete(f"{GW}/api/auth/servicios/ventas",
                      headers={"Authorization": f"Bearer {t_admin}"}, timeout=10)
print(f"Revocación: {rev.status_code}")

while True:
    t = time.time() - inicio
    r = requests.post(f"{GW}/api/ventas", headers={"Authorization": f"Bearer {t_vend}"},
                      json={"cliente_id": 1, "producto_id": 1, "cantidad": 1}, timeout=10)
    print(f"t={t:5.1f}s -> HTTP {r.status_code}")
    if r.status_code != 201:
        print(f"--> PRIMER FALLO: {t:.2f} s")
        break
    time.sleep(5)

# Rotar clave automáticamente en .env.claves
nueva = requests.post(f"{GW}/api/auth/servicios",
                      headers={"Authorization": f"Bearer {t_admin}"},
                      json={"servicio": "ventas"}, timeout=10).json()["api_key"]
p = pathlib.Path(".env.claves")
lineas = [l for l in p.read_text().splitlines() if not l.startswith("API_KEY_VENTAS=")]
lineas.append(f"API_KEY_VENTAS={nueva}")
p.write_text("\n".join(lineas) + "\n")
print("Clave rotada en .env.claves. Ejecuta: docker compose --env-file .env --env-file .env.claves up -d ventas")