# ============================================================================
# ARCHIVO: research/visualization.py
# Generación de visualizaciones para el informe
# ============================================================================

from typing import List, Dict


class ResearchVisualization:
    """Genera visualizaciones en formato texto/ASCII para el informe"""

    @staticmethod
    def print_bar_chart(data: Dict[str, float], title: str, width: int = 50):
        """Imprime gráfico de barras ASCII"""
        print(f"\n{'=' * 60}")
        print(f"{title}")
        print(f"{'=' * 60}\n")

        max_value = max(data.values()) if data else 1

        for label, value in data.items():
            bar_length = int((value / max_value) * width)
            bar = "█" * bar_length
            print(f"{label:30s} | {bar} {value:.2f}")

        print()

    @staticmethod
    def print_correlation_matrix(analysis: Dict):
        """Imprime matriz de correlación"""
        print(f"\n{'=' * 60}")
        print("MATRIZ DE CORRELACIÓN")
        print(f"{'=' * 60}\n")

        print(f"{'Variable 1':<30} | {'Variable 2':<30} | Coef. Pearson")
        print("-" * 80)

        print(f"{'Uso de MPC':<30} | {'Transacciones aprobadas':<30} | "
              f"{analysis['correlation_approved']['coefficient']:7.4f}")

        print(f"{'Uso de MPC':<30} | {'Tiempo de detección (ms)':<30} | "
              f"{analysis['correlation_time']['coefficient']:7.4f}")

        print()

    @staticmethod
    def print_scatter_plot(x: List[float], y: List[float],
                           xlabel: str, ylabel: str, title: str):
        """Imprime diagrama de dispersión ASCII simplificado"""
        print(f"\n{'=' * 60}")
        print(f"{title}")
        print(f"{'=' * 60}\n")

        # Simplificado: mostrar puntos en grupos
        with_mpc = [y[i] for i in range(len(x)) if x[i] == 1]
        without_mpc = [y[i] for i in range(len(x)) if x[i] == 0]

        print(f"{ylabel}")
        print("  │")
        print(f"  │  CON MPC    (n={len(with_mpc)}): ", end="")
        print("● " * min(len(with_mpc), 15))
        print("  │")
        print(f"  │  SIN MPC    (n={len(without_mpc)}): ", end="")
        print("○ " * min(len(without_mpc), 15))
        print("  │")
        print(f"  └{'─' * 50}> {xlabel}")
        print()

    @staticmethod
    def print_summary_table(analysis: Dict):
        """Imprime tabla resumen de resultados"""
        print(f"\n{'=' * 70}")
        print("TABLA RESUMEN - ANÁLISIS CORRELACIONAL")
        print(f"{'=' * 70}\n")

        print(f"{'Métrica':<40} | {'Valor':<20}")
        print("-" * 70)

        # Objetivo 1: Transacciones no autorizadas
        print("\nOBJETIVO 1: Relación MPC vs Transacciones Aprobadas")
        print("-" * 70)
        corr_approved = analysis['correlation_approved']
        print(f"{'Coeficiente de Pearson (r)':<40} | {corr_approved['coefficient']:>20.4f}")
        print(f"{'Interpretación':<40} | {corr_approved['interpretation']:>20}")
        print(f"{'Coeficiente de Determinación (R²)':<40} | {corr_approved['r_squared']:>20.4f}")
        print(f"{'Varianza explicada':<40} | {corr_approved['variance_explained']:>19.2f}%")

        # Objetivo 2: Tiempo de detección
        print("\nOBJETIVO 2: Relación MPC vs Tiempo de Detección")
        print("-" * 70)
        corr_time = analysis['correlation_time']
        print(f"{'Coeficiente de Pearson (r)':<40} | {corr_time['coefficient']:>20.4f}")
        print(f"{'Interpretación':<40} | {corr_time['interpretation']:>20}")
        print(f"{'Coeficiente de Determinación (R²)':<40} | {corr_time['r_squared']:>20.4f}")
        print(f"{'Varianza explicada':<40} | {corr_time['variance_explained']:>19.2f}%")

        # Tasas de detección
        print("\nTASAS DE APROBACIÓN")
        print("-" * 70)
        rates = analysis['approval_rates']
        print(f"{'Tasa con MPC':<40} | {rates['with_mpc']:>19.2f}%")
        print(f"{'Tasa sin MPC':<40} | {rates['without_mpc']:>19.2f}%")
        print(f"{'Diferencia':<40} | {rates['difference']:>19.2f}%")

        # Tiempos de procesamiento
        print("\nTIEMPOS DE PROCESAMIENTO")
        print("-" * 70)
        times = analysis['processing_times']
        print(f"{'Tiempo promedio con MPC (ms)':<40} | {times['with_mpc']:>20.2f}")
        print(f"{'Tiempo promedio sin MPC (ms)':<40} | {times['without_mpc']:>20.2f}")
        print(f"{'Diferencia (ms)':<40} | {times['difference']:>20.2f}")

        print(f"\n{'=' * 70}\n")
