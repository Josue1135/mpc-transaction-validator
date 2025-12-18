# ============================================================================
# CAMBIO 3: research/correlation_analysis.py - CALCULAR CORRECTAMENTE
# ============================================================================

import math
from typing import List, Dict


class CorrelationAnalysis:
    """Análisis estadístico de correlación para investigación"""

    @staticmethod
    def calculate_pearson_correlation(x: List[float], y: List[float]) -> float:
        """Calcula el coeficiente de correlación de Pearson"""
        if len(x) != len(y) or len(x) == 0:
            raise ValueError("Las listas deben tener la misma longitud")

        n = len(x)
        mean_x = sum(x) / n
        mean_y = sum(y) / n

        numerator = sum((x[i] - mean_x) * (y[i] - mean_y) for i in range(n))
        sum_sq_x = sum((xi - mean_x) ** 2 for xi in x)
        sum_sq_y = sum((yi - mean_y) ** 2 for yi in y)

        denominator = math.sqrt(sum_sq_x * sum_sq_y)

        if denominator == 0:
            return 0.0

        return numerator / denominator

    @staticmethod
    def interpret_correlation(r: float) -> str:
        """Interpreta el coeficiente de correlación"""
        abs_r = abs(r)

        if abs_r >= 0.90:
            strength = "Muy fuerte"
        elif abs_r >= 0.70:
            strength = "Fuerte"
        elif abs_r >= 0.50:
            strength = "Moderada"
        elif abs_r >= 0.30:
            strength = "Débil"
        else:
            strength = "Muy débil o nula"

        direction = "positiva" if r > 0 else "negativa" if r < 0 else "nula"

        return f"{strength} {direction}"

    @staticmethod
    def calculate_coefficient_determination(r: float) -> float:
        """Calcula R²"""
        return r ** 2

    @staticmethod
    def calculate_statistics(data: List[float]) -> Dict[str, float]:
        """Calcula estadísticas descriptivas"""
        n = len(data)
        if n == 0:
            return {}

        mean = sum(data) / n
        variance = sum((x - mean) ** 2 for x in data) / n
        std_dev = math.sqrt(variance)
        sorted_data = sorted(data)
        median = sorted_data[n // 2] if n % 2 == 1 else (sorted_data[n // 2 - 1] + sorted_data[n // 2]) / 2

        return {
            "mean": mean,
            "median": median,
            "std_dev": std_dev,
            "variance": variance,
            "min": min(data),
            "max": max(data),
            "range": max(data) - min(data)
        }

    @staticmethod
    def analyze_mpc_effectiveness(results: List[Dict], dataset: List) -> Dict:
        """
        🆕 VERSIÓN CORREGIDA: Analiza efectividad usando el flag has_mpc

        Args:
            results: Resultados de validaciones
            dataset: Dataset original con flag has_mpc
        """

        # 🆕 Extraer el flag MPC del dataset original
        mpc_usage = [1 if tx.has_mpc else 0 for tx in dataset]

        # Variable dependiente 1: Transacciones APROBADAS (1=aprobada, 0=rechazada)
        # IMPORTANTE: Para correlación positiva, queremos que:
        # - CON MPC (1) → MÁS aprobaciones (detección correcta de legítimas)
        # - SIN MPC (0) → MENOS aprobaciones (más fraudes pasan)
        transactions_approved = [1 if r["approved"] else 0 for r in results]

        # Variable dependiente 2: Tiempo de detección
        detection_times = [r["processing_time_ms"] for r in results]

        # 🆕 Calcular correlaciones CORRECTAMENTE
        corr_approved = CorrelationAnalysis.calculate_pearson_correlation(
            mpc_usage, transactions_approved
        )

        corr_time = CorrelationAnalysis.calculate_pearson_correlation(
            mpc_usage, detection_times
        )

        # Estadísticas por grupo
        with_mpc_results = [results[i] for i in range(len(results)) if mpc_usage[i] == 1]
        without_mpc_results = [results[i] for i in range(len(results)) if mpc_usage[i] == 0]

        # Tasas de aprobación (transacciones legítimas aprobadas)
        approved_with_mpc = sum(1 for r in with_mpc_results if r["approved"])
        approved_without_mpc = sum(1 for r in without_mpc_results if r["approved"])

        approval_rate_with_mpc = (approved_with_mpc / len(with_mpc_results) * 100) if with_mpc_results else 0
        approval_rate_without_mpc = (
                    approved_without_mpc / len(without_mpc_results) * 100) if without_mpc_results else 0

        # Tiempos promedio
        avg_time_with_mpc = sum(r["processing_time_ms"] for r in with_mpc_results) / len(
            with_mpc_results) if with_mpc_results else 0
        avg_time_without_mpc = sum(r["processing_time_ms"] for r in without_mpc_results) / len(
            without_mpc_results) if without_mpc_results else 0

        # 🆕 Detección de fraudes (rechazos correctos)
        rejected_with_mpc = len(with_mpc_results) - approved_with_mpc
        rejected_without_mpc = len(without_mpc_results) - approved_without_mpc

        rejection_rate_with_mpc = (rejected_with_mpc / len(with_mpc_results) * 100) if with_mpc_results else 0
        rejection_rate_without_mpc = (
                    rejected_without_mpc / len(without_mpc_results) * 100) if without_mpc_results else 0

        return {
            "correlation_approved": {
                "coefficient": corr_approved,
                "interpretation": CorrelationAnalysis.interpret_correlation(corr_approved),
                "r_squared": CorrelationAnalysis.calculate_coefficient_determination(corr_approved),
                "variance_explained": CorrelationAnalysis.calculate_coefficient_determination(corr_approved) * 100
            },
            "correlation_time": {
                "coefficient": corr_time,
                "interpretation": CorrelationAnalysis.interpret_correlation(corr_time),
                "r_squared": CorrelationAnalysis.calculate_coefficient_determination(corr_time),
                "variance_explained": CorrelationAnalysis.calculate_coefficient_determination(corr_time) * 100
            },
            "approval_rates": {
                "with_mpc": approval_rate_with_mpc,
                "without_mpc": approval_rate_without_mpc,
                "difference": approval_rate_with_mpc - approval_rate_without_mpc
            },
            "rejection_rates": {
                "with_mpc": rejection_rate_with_mpc,
                "without_mpc": rejection_rate_without_mpc,
                "difference": rejection_rate_with_mpc - rejection_rate_without_mpc
            },
            "processing_times": {
                "with_mpc": avg_time_with_mpc,
                "without_mpc": avg_time_without_mpc,
                "difference": avg_time_with_mpc - avg_time_without_mpc,
                "statistics": CorrelationAnalysis.calculate_statistics(detection_times)
            },
            "sample_sizes": {
                "with_mpc": len(with_mpc_results),
                "without_mpc": len(without_mpc_results),
                "total": len(results)
            }
        }
