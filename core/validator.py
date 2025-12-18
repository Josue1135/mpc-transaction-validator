# ============================================================================
# ARCHIVO: core/validator.py
# Validador principal del sistema MPC
# ============================================================================

import time
from typing import List, Dict
from datetime import datetime

from core.shamir import ShamirSecretSharing
from core.node import MPCNode
from models.data_models import TransactionData, ValidationResult
from utils.crypto import string_to_int, luhn_algorithm
from utils.display import print_separator, print_phase_header, print_transaction_summary


class MPCTransactionValidator:
    """Sistema completo de validación de transacciones usando MPC"""

    def __init__(self, num_nodes: int = 3, threshold: int = 2):
        self.num_nodes = num_nodes
        self.threshold = threshold
        self.shamir = ShamirSecretSharing()
        self.nodes = [
            MPCNode(f"Nodo-{i + 1}", performance_factor=1.0)
            for i in range(num_nodes)
        ]
        self.transaction_history = []

    def fragment_and_distribute(self, transaction: TransactionData):
        """Fragmenta datos de transacción y distribuye a nodos"""
        print_phase_header(1, "FRAGMENTACIÓN Y DISTRIBUCIÓN DE DATOS")

        sensitive_data = {
            "card_number": transaction.card_number,
            "cvv": transaction.cvv,
            "amount": str(int(transaction.amount * 100))
        }

        print("🔐 Datos sensibles a fragmentar:")
        print(f"  - Número de tarjeta: {transaction.card_number}")
        print(f"  - CVV: {'*' * len(transaction.cvv)}")
        print(f"  - Monto: ${transaction.amount:.2f}")
        print()

        for data_type, value in sensitive_data.items():
            print(f"📊 Fragmentando: {data_type.upper()}")
            secret = string_to_int(value)
            shares = self.shamir.generate_shares(secret, self.num_nodes, self.threshold)

            for node, share in zip(self.nodes, shares):
                node.receive_share(data_type, share)
            print()

        print(f"✅ Datos distribuidos en {self.num_nodes} nodos")
        print(f"🔒 Ningún nodo tiene información completa\n")
        time.sleep(0.5)

    def distributed_validation(self) -> List[ValidationResult]:
        """Ejecuta validaciones distribuidas en todos los nodos"""
        print_phase_header(2, "VALIDACIÓN DISTRIBUIDA")

        all_validations = []
        data_types = ["card_number", "amount", "cvv"]
        validation_rules = {"amount_threshold": 1000000000}

        for data_type in data_types:
            print(f"🔍 Validando: {data_type.upper()}")

            for node in self.nodes:
                result = node.validate_share(data_type, validation_rules)
                status = "✓ VÁLIDO" if result.valid else "✗ INVÁLIDO"
                print(f"  [{result.node_id}] {status}")
                all_validations.append(result)
            print()

        valid = sum(1 for v in all_validations if v.valid)
        print(f"📊 Validaciones exitosas: {valid}/{len(all_validations)}\n")
        time.sleep(0.5)

        return all_validations

    def consensus_protocol(self, validations: List[ValidationResult]) -> bool:
        """Implementa protocolo de consenso unánime"""
        print_phase_header(3, "PROTOCOLO DE CONSENSO")

        validations_by_node = {}
        for validation in validations:
            if validation.node_id not in validations_by_node:
                validations_by_node[validation.node_id] = []
            validations_by_node[validation.node_id].append(validation)

        print("🗳️  Votos de los nodos:\n")

        node_votes = {}
        for node_id, node_validations in validations_by_node.items():
            vote = all(v.valid for v in node_validations)
            node_votes[node_id] = vote

            vote_text = "APROBAR" if vote else "RECHAZAR"
            print(f"  [{node_id}] {'✓' if vote else '✗'} Voto: {vote_text}")

        consensus = all(node_votes.values())

        print("\n🎯 Resultado del Consenso:")
        if consensus:
            print("  ✅ CONSENSO ALCANZADO - UNÁNIME")
        else:
            print("  ❌ CONSENSO FALLIDO")

        print()
        time.sleep(0.5)
        return consensus

    def validate_transaction(self, transaction: TransactionData) -> Dict:
        """
        Ejecuta el proceso completo de validación MPC

        CORRECCIÓN IMPORTANTE:
        - Los nodos MPC validan INTEGRIDAD de fragmentos (siempre pasan si están bien formados)
        - Las validaciones de NEGOCIO (Luhn, límite) se hacen DESPUÉS del consenso
        - Esto refleja el funcionamiento REAL de MPC
        """
        start_time = time.time()

        print("\n" + "🔐" * 35)
        print("SISTEMA DE VALIDACIÓN MPC - NUEVA TRANSACCIÓN")
        print("🔐" * 35 + "\n")

        print(f"📋 Transacción ID: {transaction.transaction_id}")
        print(f"  Monto: ${transaction.amount:.2f}")
        print(f"  Límite: ${transaction.card_limit:.2f}")
        print(f"  Tarjeta: ****{transaction.card_number[-4:]}")
        print()
        time.sleep(0.3)

        # FASE 1: Fragmentar y distribuir
        self.fragment_and_distribute(transaction)

        # FASE 2: Validación distribuida (SOLO integridad de fragmentos)
        validations = self.distributed_validation()

        # FASE 3: Consenso (sobre integridad de fragmentos)
        mpc_consensus = self.consensus_protocol(validations)

        # FASE 4: Validaciones de NEGOCIO (estas SÍ validan la transacción)
        print_phase_header(4, "VALIDACIONES DE NEGOCIO")

        luhn_valid = False
        amount_valid = False

        if mpc_consensus:
            print("✅ Consenso MPC alcanzado: Fragmentos íntegros")
            print("   Procediendo con validaciones de negocio...\n")

            # Validación 1: Algoritmo de Luhn
            print("🔢 Ejecutando Algoritmo de Luhn...")
            luhn_valid = luhn_algorithm(transaction.card_number)
            status = "✓ VÁLIDO" if luhn_valid else "✗ INVÁLIDO"
            print(f"  Resultado: {status}")
            print(f"  Tarjeta: {transaction.card_number}")
            print()

            # Validación 2: Límite de crédito
            print("💳 Verificando Límite de Crédito...")
            amount_valid = transaction.amount <= transaction.card_limit
            status = "✓ DENTRO DEL LÍMITE" if amount_valid else "✗ EXCEDE LÍMITE"
            print(f"  Resultado: {status}")
            print(f"  Monto solicitado: ${transaction.amount:.2f}")
            print(f"  Límite disponible: ${transaction.card_limit:.2f}")

            if amount_valid:
                remaining = transaction.card_limit - transaction.amount
                print(f"  Crédito restante: ${remaining:.2f}")
            else:
                excess = transaction.amount - transaction.card_limit
                print(f"  Exceso: ${excess:.2f}")
        else:
            print("❌ Consenso MPC fallido: Fragmentos no íntegros")
            print("   Validaciones de negocio omitidas\n")

        print()
        time.sleep(0.3)

        # RESULTADO FINAL
        # Una transacción se aprueba SI:
        # 1. Consenso MPC OK (fragmentos íntegros)
        # 2. Tarjeta válida (Luhn)
        # 3. Dentro del límite
        final_approval = mpc_consensus and luhn_valid and amount_valid

        print_separator("=")
        print("🎯 RESULTADO FINAL DE LA TRANSACCIÓN")
        print_separator("=")
        print()

        if final_approval:
            print("✅✅✅ TRANSACCIÓN APROBADA ✅✅✅")
            print()
            print("  ✓ Integridad MPC verificada (consenso unánime)")
            print("  ✓ Número de tarjeta válido (Algoritmo de Luhn)")
            print("  ✓ Monto dentro del límite de crédito")
            print()
            print("  🔒 Seguridad MPC: Datos nunca estuvieron completos en un solo nodo")
        else:
            print("❌❌❌ TRANSACCIÓN RECHAZADA ❌❌❌")
            print()
            print("  Razones de rechazo:")
            print(f"  {'✗' if not mpc_consensus else '✓'} Consenso MPC")
            print(f"  {'✗' if not luhn_valid else '✓'} Validación Luhn")
            print(f"  {'✗' if not amount_valid else '✓'} Límite de crédito")
            print()

            if not luhn_valid:
                print("  ⚠️  COMPRA NO AUTORIZADA DETECTADA: Tarjeta inválida")
            if not amount_valid:
                print("  ⚠️  COMPRA NO AUTORIZADA DETECTADA: Excede límite")

        elapsed_time = (time.time() - start_time) * 1000
        print()
        print(f"⏱️  Tiempo total de procesamiento: {elapsed_time:.2f} ms")
        print()
        print_separator("=")

        # Resultado para análisis
        result = {
            "transaction_id": transaction.transaction_id,
            "approved": final_approval,
            "mpc_consensus": mpc_consensus,
            "luhn_check": luhn_valid,
            "amount_check": amount_valid,
            "timestamp": time.time(),
            "processing_time_ms": elapsed_time,
            "num_nodes": self.num_nodes,
            "threshold": self.threshold,
            "amount": transaction.amount,
            "card_limit": transaction.card_limit,
            # NUEVO: Flag para análisis de "compra no autorizada"
            "unauthorized_detected": not final_approval,
            "unauthorized_reason": self._get_rejection_reason(mpc_consensus, luhn_valid, amount_valid)
        }

        self.transaction_history.append(result)
        return result


    def get_system_statistics(self) -> Dict:
        """Retorna estadísticas del sistema"""
        if not self.transaction_history:
            return {"message": "No hay transacciones procesadas"}

        total = len(self.transaction_history)
        approved = sum(1 for t in self.transaction_history if t["approved"])
        avg_time = sum(t["processing_time_ms"] for t in self.transaction_history) / total

        return {
            "total_transactions": total,
            "approved_transactions": approved,
            "rejected_transactions": total - approved,
            "approval_rate": (approved / total) * 100,
            "avg_processing_time_ms": avg_time,
            "num_nodes": self.num_nodes,
            "threshold": self.threshold
        }
    def _get_rejection_reason(self, mpc_consensus: bool, luhn_valid: bool, amount_valid: bool) -> str:
        """Determina la razón de rechazo"""
        if not mpc_consensus:
            return "Fragmentos no íntegros"
        elif not luhn_valid:
            return "Tarjeta inválida (fraude)"
        elif not amount_valid:
            return "Excede límite (fraude)"
        else:
            return "Aprobada"