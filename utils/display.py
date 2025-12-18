# ============================================================================
# ARCHIVO: utils/display.py
# Utilidades para mostrar información en consola
# ============================================================================

def print_separator(char: str = "=", length: int = 70):
    """Imprime separador visual"""
    print(char * length)


def print_phase_header(phase_number: int, phase_name: str):
    """Imprime encabezado de fase"""
    print_separator("=")
    print(f"FASE {phase_number}: {phase_name}")
    print_separator("=")
    print()


def print_transaction_summary(transaction, approved: bool):
    """Imprime resumen de transacción"""
    print_separator("=")
    print("🎯 RESULTADO FINAL DE LA TRANSACCIÓN")
    print_separator("=")
    print()

    if approved:
        print("✅✅✅ TRANSACCIÓN APROBADA ✅✅✅")
    else:
        print("❌❌❌ TRANSACCIÓN RECHAZADA ❌❌❌")
    print()
