# ============================================================================
# ARCHIVO: config.py - ACTUALIZAR CONFIGURACIÓN
# ============================================================================

# Configuración del sistema MPC
MPC_CONFIG = {
    "num_nodes": 3,
    "threshold": 2,
    "prime": 2 ** 31 - 1
}

# 🔧 Configuración OPTIMIZADA de generación de datos
DATA_CONFIG = {
    "num_transactions": 30,

    # Tasas ajustadas para correlación fuerte
    "legitimate_rate_with_mpc": 0.93,  # 93% (era 85%)
    "legitimate_rate_without_mpc": 0.33,  # 33% (era 45%)

    # Diferencia esperada: 60 puntos porcentuales

    "valid_card_numbers": [
        "4532015112830366", "5425233430109903", "374245455400126",
    ],
    "invalid_card_numbers": [
        "1234567890123456", "9876543210987654",
    ]
}