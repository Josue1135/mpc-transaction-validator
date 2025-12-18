# ============================================================================
# ARCHIVO: core/shamir.py
# Implementación del algoritmo de Shamir Secret Sharing
# ============================================================================

import random
from typing import List
from models.data_models import Share


class ShamirSecretSharing:
    """Implementa el esquema de Shamir para compartir secretos"""

    def __init__(self, prime: int = 2 ** 31 - 1):
        self.prime = prime

    def _evaluate_polynomial(self, coefficients: List[int], x: int) -> int:
        """Evalúa un polinomio en un punto x"""
        result = 0
        for i, coef in enumerate(coefficients):
            result = (result + coef * pow(x, i, self.prime)) % self.prime
        return result

    def generate_shares(self, secret: int, num_shares: int, threshold: int) -> List[Share]:
        """Genera shares del secreto usando un polinomio aleatorio"""
        if threshold > num_shares:
            raise ValueError("El umbral no puede ser mayor que el número de shares")

        if secret >= self.prime:
            secret = secret % self.prime

        coefficients = [secret]
        for _ in range(threshold - 1):
            coefficients.append(random.randint(1, self.prime - 1))

        shares = []
        for x in range(1, num_shares + 1):
            y = self._evaluate_polynomial(coefficients, x)
            shares.append(Share(x=x, y=y, node_id=f"Nodo-{x}"))

        return shares

    def reconstruct_secret(self, shares: List[Share]) -> int:
        """Reconstruye el secreto usando interpolación de Lagrange"""
        if not shares:
            raise ValueError("Se necesita al menos un share")

        secret = 0

        for i, share_i in enumerate(shares):
            numerator = 1
            denominator = 1

            for j, share_j in enumerate(shares):
                if i != j:
                    numerator = (numerator * (-share_j.x)) % self.prime
                    denominator = (denominator * (share_i.x - share_j.x)) % self.prime

            lagrange_coef = (numerator * pow(denominator, -1, self.prime)) % self.prime
            secret = (secret + share_i.y * lagrange_coef) % self.prime

        return secret % self.prime
