| Secreto | Dónde | Quién lo usa | Cómo se rotaría | ¿Visible en docker inspect? |
|---|---|---|---|---|
| MYSQL_ROOT_PASSWORD | .env | mysql | cambiar en .env, recrear mysql (y ALTER USER) | Sí (variable de entorno) |
| MYSQL_PASSWORD | .env | mysql, clientes, productos | igual; actualizar DATABASE_URL y recrear servicios | Sí (en DATABASE_URL) |
| JWT_SECRET | .env | auth (firma), gateway (verifica) | generar otro, recrear auth y gateway; los tokens vigentes dejan de servir | Sí |
| ADMIN_PASSWORD | .env | auth (usuario admin) | cambiar en .env y en la base de auth | Sí |
| API_KEY_GATEWAY / VENTAS / IA / IMAGENES | .env.claves | gateway y servicios (validan con Auth) | volver a correr registrar_servicios.py y recrear servicios | Sí |
| S3_ADMIN_KEY / S3_ADMIN_SECRET | .env y seaweed/s3.json | seaweedfs, scripts locales, imagenes | cambiar en ambos y recrear seaweedfs | Sí (imagenes) |
| Secreto de svc-imagenes | seaweed/s3.json | imagenes | cambiar en s3.json y en el servicio | (revisar) |
| Claves de RabbitMQ | scripts/usuarios_rabbitmq.sh / .env | servicios con cola | rabbitmqctl change_password y recrear servicios | (revisar) |
| clave_datos | secretos/clave_datos.txt | clientes (AES-GCM) | script de rotación de la Parte F | No (Docker secret, archivo) |
| clave_indice | secretos/clave_indice.txt | clientes (HMAC) | descifrar correos y recalcular índices | No (Docker secret) |
| CLAVE_MAESTRA | .env | respaldo_cifrado.py (local) | rotar_maestra.py de la Parte F | No (solo script local) |