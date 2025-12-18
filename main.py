# ============================================================================
# ARCHIVO: main.py
# Punto de entrada principal del sistema
# ============================================================================

from core.validator import MPCTransactionValidator
from models.data_models import TransactionData
from config import MPC_CONFIG
import time


def print_menu():
    """Muestra el menú interactivo"""
    print("\n" + "=" * 70)
    print("SIMULADOR MPC - VALIDACIÓN DE TRANSACCIONES")
    print("=" * 70)
    print("\n1. Transacción VÁLIDA")
    print("2. Transacción INVÁLIDA (excede límite)")
    print("3. Transacción INVÁLIDA (tarjeta inválida)")
    print("4. Transacción PERSONALIZADA")
    print("5. Ver estadísticas")
    print("6. Ejecutar batería completa (3 casos)")
    print("0. Salir")
    print("=" * 70)


def run_interactive_mode():
    """Ejecuta el simulador en modo interactivo"""
    validator = MPCTransactionValidator(
        num_nodes=MPC_CONFIG["num_nodes"],
        threshold=MPC_CONFIG["threshold"]
    )

    while True:
        print_menu()
        choice = input("\nSelecciona una opción: ").strip()

        if choice == "1":
            transaction = TransactionData(
                transaction_id="TX001",
                card_number="4532015112830366",
                cvv="123",
                amount=150.00,
                card_limit=5000.00,
                expiry_date="12/26",
                cardholder_name="Juan Pérez"
            )
            validator.validate_transaction(transaction)
            input("\nPresiona ENTER para continuar...")

        elif choice == "2":
            transaction = TransactionData(
                transaction_id="TX002",
                card_number="4532015112830366",
                cvv="456",
                amount=6000.00,
                card_limit=5000.00,
                expiry_date="12/26",
                cardholder_name="María García"
            )
            validator.validate_transaction(transaction)
            input("\nPresiona ENTER para continuar...")

        elif choice == "3":
            transaction = TransactionData(
                transaction_id="TX003",
                card_number="1234567890123456",
                cvv="789",
                amount=100.00,
                card_limit=5000.00,
                expiry_date="12/26",
                cardholder_name="Pedro López"
            )
            validator.validate_transaction(transaction)
            input("\nPresiona ENTER para continuar...")

        elif choice == "4":
            print("\n--- Transacción Personalizada ---")
            card = input("Número de tarjeta (16 dígitos): ").strip()
            cvv = input("CVV (3 dígitos): ").strip()
            amount = float(input("Monto: $"))
            limit = float(input("Límite: $"))
            name = input("Nombre: ").strip()

            transaction = TransactionData(
                transaction_id=f"TX{int(time.time())}",
                card_number=card,
                cvv=cvv,
                amount=amount,
                card_limit=limit,
                expiry_date="12/26",
                cardholder_name=name
            )
            validator.validate_transaction(transaction)
            input("\nPresiona ENTER para continuar...")

        elif choice == "5":
            stats = validator.get_system_statistics()
            print("\n" + "=" * 70)
            print("ESTADÍSTICAS DEL SISTEMA")
            print("=" * 70)
            if "message" in stats:
                print(f"\n{stats['message']}")
            else:
                print(f"\n📊 Total: {stats['total_transactions']}")
                print(f"✅ Aprobadas: {stats['approved_transactions']}")
                print(f"❌ Rechazadas: {stats['rejected_transactions']}")
                print(f"📈 Tasa de aprobación: {stats['approval_rate']:.1f}%")
                print(f"⏱️  Tiempo promedio: {stats['avg_processing_time_ms']:.2f} ms")
            input("\nPresiona ENTER para continuar...")

        elif choice == "6":
            print("\n🧪 EJECUTANDO BATERÍA DE PRUEBAS...")
            test_cases = [
                ("Válida", "4532015112830366", "123", 150.00, 5000.00),
                ("Excede límite", "4532015112830366", "456", 6000.00, 5000.00),
                ("Tarjeta inválida", "1234567890123456", "789", 100.00, 5000.00),
            ]

            for idx, (name, card, cvv, amount, limit) in enumerate(test_cases, 1):
                print(f"\n📝 Prueba {idx}: {name}")
                transaction = TransactionData(
                    transaction_id=f"TX{idx:03d}",
                    card_number=card,
                    cvv=cvv,
                    amount=amount,
                    card_limit=limit,
                    expiry_date="12/26"
                )
                validator.validate_transaction(transaction)
                time.sleep(1)

            input("\nPresiona ENTER para continuar...")

        elif choice == "0":
            print("\n👋 ¡Gracias por usar el Simulador MPC!\n")
            break

        else:
            print("\n❌ Opción inválida")
            time.sleep(1)


if __name__ == "__main__":
    print("\n" + "🔐" * 35)
    print("SISTEMA MPC - VALIDACIÓN DE TRANSACCIONES")
    print("🔐" * 35 + "\n")
    run_interactive_mode()