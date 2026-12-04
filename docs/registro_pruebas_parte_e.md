mkdir -p docs
cat << 'EOF' > docs/registro_pruebas_parte_e.md
# Registro de pruebas — TiendaIA

| # | Prueba | Procedimiento | Resultado obtenido | Evidencia |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Rendimiento | `bench_cifrado.py`: MB/s de AES-GCM, Fernet y SHA-256 con 1, 10 y 100 MB | Pruebas ejecutadas y gráfica generada | `grafica_cifrado_mbs.png` |
| 2 | Sobrecarga en la API | `medir_clientes.py lab6` (`N=100` `POST /api/clientes`) tras `generar_carga.py` | `lab6`: `N=100`, `media=53.0 ms`, `p95=55.8 ms` (`errores=0` en carga) | Salida de `medir_clientes.py lab6` y `generar_carga.py` |
| 3 | Datos en reposo | `SELECT * FROM clientes` en MySQL | `correo` en texto plano (`VARCHAR(120)`) en la implementación actual | Consulta MySQL y `clientes/app.py` |
| 4 | Integridad | Alterar `correo` (`id: 121`) en MySQL, `GET` y `DELETE` | `GET` devolvió `200` con dato alterado (sin cifrado en `correo`) y `DELETE` `204`; integridad/cifrado en `auth`, `imagenes` y `bench_cifrado.py` | Salidas de MySQL, `curl` y `grep` |
| 5 | Índice ciego | Buscar con mayúsculas/espacios distintos; registrar correo repetido (`409`) | [Pendiente de completar / verificar] | Respuesta `409` y consulta |
| 6 | Llave incorrecta | Comprobar secretos, recrear `clientes` y consultar cliente `1` | Sin `secretos/clave_datos.txt` ni `.env.claves`; recreado con `--env-file .env` y `GET /api/clientes/1` en `200` | Salidas de `docker compose` y `curl` |
| 7 | TLS | `curl -I http://localhost/health` (`308`), `curl -D` (`200` + `HSTS`) y `openssl s_client` (`-tls1_2` y `-tls1_1`) | `308` a HTTPS; `200 OK` con `Strict-Transport-Security: max-age=31536000` vía Caddy; TLS 1.2 `ECDHE-ECDSA-AES128-GCM-SHA256`; TLS 1.1 rechazado (`alert protocol version`, alert `70`) | Salidas de `curl` y `openssl s_client` |
| 8 | Respaldo cifrado | Respaldar, abrir objeto en el bucket, restaurar y verificar SHA-256 | [Pendiente de completar / verificar] | Objeto en bucket, restauración y SHA-256 |
| 9 | Secretos | Escaneo de Trivy sobre el repositorio | [Pendiente de completar / verificar] | Salida de Trivy |
EOF
git status -s