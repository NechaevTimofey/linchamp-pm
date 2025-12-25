import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from hashlib import sha256


class CryptoService:
    """
    AES-GCM шифрование данных на основе мастер-пароля.
    """

    NONCE_SIZE = 12

    @staticmethod
    def _derive_key(password: str) -> bytes:
        return sha256(password.encode("utf-8")).digest()

    @classmethod
    def encrypt(cls, data: bytes, password: str) -> bytes:
        key = cls._derive_key(password)
        aesgcm = AESGCM(key)
        nonce = os.urandom(cls.NONCE_SIZE)
        encrypted = aesgcm.encrypt(nonce, data, None)
        return nonce + encrypted

    @classmethod
    def decrypt(cls, data: bytes, password: str) -> bytes:
        key = cls._derive_key(password)
        nonce = data[:cls.NONCE_SIZE]
        ciphertext = data[cls.NONCE_SIZE:]
        aesgcm = AESGCM(key)
        return aesgcm.decrypt(nonce, ciphertext, None)
