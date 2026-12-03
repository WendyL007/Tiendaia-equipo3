"""Cifrado de datos personales a nivel de aplicación (Lab. 7, AES-256-GCM)."""
import base64
import hashlib
import hmac
import os

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def _clave(nombre: str) -> bytes:
    """Lee <nombre>_FILE (Docker secret) o, si no existe, la variable <nombre>."""
    ruta = os.getenv(f"{nombre}_FILE")
    valor = open(ruta).read().strip() if ruta else os.environ[nombre]
    return base64.b64decode(valor)


_aes = AESGCM(_clave("CLAVE_DATOS"))
_k_indice = _clave("CLAVE_INDICE")


class DatoAlterado(Exception):
    """El dato cifrado fue modificado o la llave es incorrecta."""


def cifrar(texto: str, contexto: bytes = b"tiendaia") -> str:
    """AES-256-GCM: devuelve base64(nonce + cifrado + etiqueta)."""
    nonce = os.urandom(12)  # único en cada cifrado
    return base64.b64encode(
        nonce + _aes.encrypt(nonce, texto.encode(), contexto)).decode()


def descifrar(token: str, contexto: bytes = b"tiendaia") -> str:
    crudo = base64.b64decode(token)
    try:
        return _aes.decrypt(crudo[:12], crudo[12:], contexto).decode()
    except InvalidTag:
        raise DatoAlterado("El dato cifrado fue modificado o la clave es incorrecta")


def indice(texto: str) -> str:
    """Índice ciego: HMAC-SHA256 del texto normalizado."""
    return hmac.new(_k_indice, texto.strip().lower().encode(),
                    hashlib.sha256).hexdigest()