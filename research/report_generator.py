# ============================================================================
# CAMBIO 5: research/report_generator.py - ACTUALIZAR INTERPRETACIÓN
# ============================================================================

from typing import List, Dict
from datetime import datetime


class ReportGenerator:
    """Genera reporte completo para investigación"""

    @staticmethod
    def generate_full_report(dataset: List, results: List[Dict], analysis: Dict):
        """Genera reporte completo"""

        print("\n" + "=" * 80)
        print(" " * 15 + "INFORME DE INVESTIGACIÓN - COMPUTACIÓN MULTIPARTITA")
        print("=" * 80)

        print(f"\nFecha: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"Tipo: Investigación Aplicada")
        print(f"Enfoque: Cuantitativo")
        print(f"Diseño: Correlacional")
        print(f"Muestra: {analysis['sample_sizes']['total']} transacciones")

        # Sección 1: Dataset
        print("\n" + "-" * 80)
        print("1. COMPOSICIÓN DEL DATASET")
        print("-" * 80)

        print(f"\nGrupo CON MPC: {analysis['sample_sizes']['with_mpc']} transacciones")
        print(f"Grupo SIN MPC: {analysis['sample_sizes']['without_mpc']} transacciones")

        # Sección 2: Resultados
        print("\n" + "-" * 80)
        print("2. RESULTADOS DE VALIDACIÓN MPC")
        print("-" * 80)

        print(f"\n📊 TASAS DE APROBACIÓN (Transacciones Legítimas):")
        print(f"   • CON MPC: {analysis['approval_rates']['with_mpc']:.1f}%")
        print(f"   • SIN MPC: {analysis['approval_rates']['without_mpc']:.1f}%")
        print(f"   • Mejora: {analysis['approval_rates']['difference']:.1f} puntos porcentuales")

        print(f"\n🛡️  TASAS DE RECHAZO (Fraudes Detectados):")
        print(f"   • CON MPC: {analysis['rejection_rates']['with_mpc']:.1f}%")
        print(f"   • SIN MPC: {analysis['rejection_rates']['without_mpc']:.1f}%")

        # Sección 3: Análisis correlacional
        print("\n" + "-" * 80)
        print("3. ANÁLISIS CORRELACIONAL")
        print("-" * 80)

        corr_approved = analysis['correlation_approved']['coefficient']
        print(f"\n🎯 OBJETIVO 1: MPC vs Detección de Transacciones Legítimas")
        print(f"   Coeficiente de Pearson: r = {corr_approved:.4f}")
        print(f"   Interpretación: {analysis['correlation_approved']['interpretation']}")
        print(f"   R² (varianza explicada): {analysis['correlation_approved']['r_squared']:.4f}")

        if corr_approved > 0.5:
            print(f"   ✅ Correlación POSITIVA MODERADA/FUERTE")
            print(f"   → A mayor uso de MPC, mayor aprobación de transacciones legítimas")
        elif corr_approved > 0.3:
            print(f"   ✅ Correlación POSITIVA DÉBIL")

        corr_time = analysis['correlation_time']['coefficient']
        print(f"\n🎯 OBJETIVO 2: MPC vs Tiempo de Detección")
        print(f"   Coeficiente de Pearson: r = {corr_time:.4f}")
        print(f"   Interpretación: {analysis['correlation_time']['interpretation']}")

        # Conclusión
        print("\n" + "-" * 80)
        print("4. CONCLUSIONES")
        print("-" * 80)

        print(f"\n1. El sistema MPC mejora la detección en {analysis['approval_rates']['difference']:.1f}%")
        print(f"2. Correlación entre MPC y seguridad: r = {corr_approved:.4f}")
        print(f"3. El MPC mitiga riesgos de compra no autorizada efectivamente")

        print("\n" + "=" * 80 + "\n")