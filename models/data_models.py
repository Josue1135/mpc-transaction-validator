# ============================================================================
# ARCHIVO: models/data_models.py
# Modelos de datos del sistema
# ============================================================================

from dataclasses import dataclass
from typing import Optional

@dataclass
class Share:
    """Representa un fragmento de secreto compartido"""
    x: int
    y: int
    node_id: str

@dataclass
class ValidationResult:
    """Resultado de validación de un nodo"""
    node_id: str
    valid: bool
    validation_type: str
    timestamp: float
    details: str = ""

@dataclass
class TransactionData:
    """Datos de una transacción"""
    card_number: str
    cvv: str
    amount: float
    expiry_date: str
    card_limit: float
    cardholder_name: str = "Usuario Demo"
    transaction_id: Optional[str] = None
    has_mpc: bool = False