# ============================================================================
# ARCHIVO: utils/crypto.py
# Utilidades criptográficas
# ============================================================================

import hashlib


def string_to_int(s: str) -> int:
    """Convierte string a entero para usar como secreto"""
    hash_obj = hashlib.sha256(s.encode())
    return int(hash_obj.hexdigest()[:15], 16)


def luhn_algorithm(card_number: str) -> bool:
    """Valida número de tarjeta con algoritmo de Luhn"""

    def digits_of(n):
        return [int(d) for d in str(n)]

    digits = digits_of(card_number)
    odd_digits = digits[-1::-2]
    even_digits = digits[-2::-2]

    checksum = sum(odd_digits)
    for d in even_digits:
        checksum += sum(digits_of(d * 2))

    return checksum % 10 == 0