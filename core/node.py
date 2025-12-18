# ============================================================================
# ARCHIVO: core/node.py - VERSIÓN
# Nodo MPC con validaciones ajustadas para investigación correlacional
# ============================================================================

import random
import time
from typing import Dict, List
from models.data_models import Share, ValidationResult


class MPCNode:
    """Representa un nodo computacional en el sistema MPC"""

    def __init__(self, node_id: str, performance_factor: float = 1.0):
        self.node_id = node_id
        self.shares = {}
        self.performance_factor = performance_factor
        self.validation_history = []
        self.prime = 2 ** 31 - 1

    def receive_share(self, data_type: str, share: Share):
        """Recibe y almacena un fragmento de dato"""
        self.shares[data_type] = share

    def validate_share(self, data_type: str, validation_rules: Dict) -> ValidationResult:
        """
        Valida el fragmento sin conocer el valor completo

        AJUSTE CRÍTICO: Las validaciones ahora son más realistas
        Los fragmentos NO contienen suficiente información para validaciones complejas
        Por lo tanto, los nodos aprueban fragmentos que están bien formados
        """
        processing_time = random.uniform(0.05, 0.15) * self.performance_factor
        time.sleep(processing_time)

        share = self.shares.get(data_type)
        if not share:
            return ValidationResult(
                node_id=self.node_id,
                valid=False,
                validation_type=f"Missing {data_type}",
                timestamp=time.time(),
                details=f"No se encontró share para {data_type}"
            )

        # NUEVO: Validaciones más permisivas y realistas
        is_valid = True
        validation_type = ""
        details = ""

        if data_type == "card_number":
            # Solo verificar que el share existe y está en rango válido
            is_valid = 0 < share.y < self.prime
            validation_type = "Integridad de fragmento de tarjeta"
            details = f"Fragmento bien formado: {is_valid}"

        elif data_type == "amount":
            # Los nodos NO pueden validar límites con solo un fragmento
            # Solo verifican que el fragmento esté bien formado
            is_valid = 0 < share.y < self.prime
            validation_type = "Integridad de fragmento de monto"
            details = f"Fragmento bien formado: {is_valid}"

        elif data_type == "cvv":
            # Verificar que el fragmento esté en rango
            is_valid = 0 < share.y < self.prime
            validation_type = "Integridad de fragmento CVV"
            details = f"Fragmento bien formado: {is_valid}"
        else:
            validation_type = "Validación genérica"
            details = "Validación básica de fragmento"
            is_valid = True  # Por defecto aceptar

        result = ValidationResult(
            node_id=self.node_id,
            valid=is_valid,
            validation_type=validation_type,
            timestamp=time.time(),
            details=details
        )

        self.validation_history.append(result)
        return result

    def get_statistics(self) -> Dict:
        """Retorna estadísticas del nodo"""
        total = len(self.validation_history)
        successful = sum(1 for v in self.validation_history if v.valid)

        return {
            "node_id": self.node_id,
            "total_validations": total,
            "successful_validations": successful,
            "success_rate": successful / total if total > 0 else 0
        }
