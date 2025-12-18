from research.dataset_generator import DatasetGenerator

# Crear generador
generator = DatasetGenerator(seed=42)

# Generar 30 transacciones
dataset = generator.generate_dataset(num_records=30, mpc_enabled_ratio=0.5)

# Ver resumen
generator.print_dataset_summary(dataset)

# Mostrar primeras 10
print("\n📋 Primeras 10 transacciones:")
print("-" * 90)
print(f"{'ID':<8} {'Tarjeta válida?':<15} {'Dentro límite?':<15} {'¿Aprobará?':<12}")
print("-" * 90)

for tx in dataset[:10]:
    valid_card = "✓ SÍ" if tx.card_number in generator.valid_cards else "✗ NO"
    within_limit = "✓ SÍ" if tx.amount <= tx.card_limit else "✗ NO"
    will_approve = "✅ SÍ" if (valid_card == "✓ SÍ" and within_limit == "✓ SÍ") else "❌ NO"

    print(f"{tx.transaction_id:<8} {valid_card:<15} {within_limit:<15} {will_approve:<12}")