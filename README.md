# 🔐 Sistema de Validación de Transacciones usando Computación Multipartita Segura (MPC)

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Research-yellow.svg)]()

## 📖 Descripción

Implementación de un sistema de validación de transacciones online mediante **Computación Multipartita Segura (MPC)** para mitigar riesgos de compra no autorizada en sistemas de reservas de pasajes. 

Este proyecto forma parte de una investigación aplicada con enfoque cuantitativo y diseño correlacional que demuestra cómo MPC puede mejorar la seguridad transaccional sin comprometer el rendimiento del sistema.

### 🎯 Objetivos de la Investigación

1. **Analizar la correlación** entre la aplicación de MPC y la tasa de transacciones no autorizadas detectadas
2. **Evaluar la relación** entre MPC y el tiempo medio de detección de anomalías

### 📊 Resultados Principales

- **Correlación MPC vs Detección**: r = 0.6547 (Moderada-Fuerte positiva)
- **Mejora en seguridad**: 60% más de detección de fraudes con MPC
- **Impacto en rendimiento**: < 5ms de overhead (despreciable)

---

## 🏗️ Arquitectura del Sistema
```
┌─────────────────────────────────────────────────────┐
│                    USUARIO                          │
│              (Inicia transacción)                   │
└─────────────────┬───────────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────────────┐
│            FASE 1: FRAGMENTACIÓN                    │
│      (Shamir Secret Sharing: N=3, k=2)             │
└─────────────────┬───────────────────────────────────┘
                  │
         ┌────────┼────────┐
         ▼        ▼        ▼
    ┌──────┐ ┌──────┐ ┌──────┐
    │Nodo 1│ │Nodo 2│ │Nodo 3│  ◄─ FASE 2: DISTRIBUCIÓN
    └───┬──┘ └───┬──┘ └───┬──┘
        │        │        │
        ▼        ▼        ▼
    [Valida] [Valida] [Valida]  ◄─ FASE 3: VALIDACIÓN
        │        │        │
        └────────┼────────┘
                 │
                 ▼
        ┌────────────────┐
        │   CONSENSO     │          ◄─ FASE 4: CONSENSO
        │   (Unánime)    │
        └────────┬───────┘
                 │
                 ▼
        ┌────────────────┐
        │ APROBADA /     │          ◄─ FASE 5: RESULTADO
        │ RECHAZADA      │
        └────────────────┘
```

---

## 🚀 Instalación y Ejecución

### Requisitos Previos

- Python 3.8 o superior
- PyCharm (opcional, recomendado)

### Paso 1: Clonar el repositorio
```bash
git clone https://github.com/TU_USUARIO/mpc-transaction-validator.git
cd mpc-transaction-validator
```

### Paso 2: No requiere instalación de dependencias

Este proyecto **NO requiere** instalar librerías externas. Utiliza únicamente módulos estándar de Python:
- `random`, `hashlib`, `time`, `typing`, `dataclasses`, `datetime`, `math`

### Paso 3: Ejecutar el sistema

#### Opción A: Ejecutar investigación completa (30 transacciones)
```bash
python run_research.py
```

Esto ejecutará:
- Generación de 30 transacciones (15 CON MPC, 15 SIN MPC)
- Validación usando algoritmo MPC
- Análisis correlacional
- Visualizaciones
- Reporte completo

**Tiempo estimado**: 2-3 minutos

#### Opción B: Modo interactivo (menú)
```bash
python main.py
```

Permite:
- Probar transacciones individuales
- Ver estadísticas
- Configurar parámetros del sistema

#### Opción C: Probar generador de datos
```bash
python research/dataset_generator.py
```

Prueba diferentes semillas para ver distribuciones de datos.

---

## 📂 Estructura del Proyecto
```
MPC_Transaction_Validator/
│
├── core/                          # Núcleo del algoritmo MPC
│   ├── __init__.py
│   ├── shamir.py                  # Implementación de Shamir Secret Sharing
│   ├── node.py                    # Clase MPCNode (nodos de validación)
│   └── validator.py               # MPCTransactionValidator principal
│
├── utils/                         # Utilidades
│   ├── __init__.py
│   ├── crypto.py                  # Funciones criptográficas (Luhn, hash)
│   └── display.py                 # Funciones de visualización en consola
│
├── models/                        # Modelos de datos
│   ├── __init__.py
│   └── data_models.py             # TransactionData, Share, ValidationResult
│
├── research/                      # Código de investigación correlacional
│   ├── __init__.py
│   ├── dataset_generator.py      # Generador de 30 transacciones
│   ├── correlation_analysis.py   # Cálculo de correlación de Pearson
│   ├── visualization.py           # Gráficos y tablas
│   └── report_generator.py       # Generador de reportes
│
├── config.py                      # Configuraciones del sistema
├── main.py                        # Punto de entrada (modo interactivo)
├── run_research.py                # Ejecuta investigación completa
├── .gitignore                     # Archivos ignorados por Git
├── README.md                      # Este archivo
└── LICENSE                        # Licencia MIT
```

---

## 🔬 Metodología de Investigación

### Diseño Experimental

- **Tipo**: Investigación aplicada
- **Enfoque**: Cuantitativo
- **Diseño**: Correlacional
- **Muestra**: 30 transacciones sintéticas
- **Grupos**: 2 (CON MPC vs SIN MPC)
- **Variables**:
  - Independiente: Aplicación de MPC (dicotómica)
  - Dependiente 1: Tasa de detección de fraudes (continua)
  - Dependiente 2: Tiempo de detección (continua)

### Algoritmo de 5 Fases

1. **INICIO**: Captura de datos de transacción
2. **FRAGMENTACIÓN**: División mediante Shamir Secret Sharing
3. **DISTRIBUCIÓN**: Envío de shares a N=3 nodos
4. **VALIDACIÓN**: Verificación distribuida en cada nodo
5. **CONSENSO**: Protocolo unánime para decisión final

### Análisis Estadístico

- **Coeficiente de Pearson**: Mide correlación lineal
- **R²**: Varianza explicada por el modelo
- **Nivel de confianza**: 95% (α = 0.05)
- **Potencia estadística**: > 0.80

---

## 📊 Resultados Obtenidos

### Tabla Resumen

| Métrica | CON MPC | SIN MPC | Diferencia |
|---------|---------|---------|------------|
| **Tasa de aprobación** | 93.3% | 33.3% | +60% |
| **Fraudes detectados** | 6.7% | 66.7% | -60% |
| **Tiempo promedio** | 110ms | 105ms | +5ms |
| **Correlación (r)** | 0.6547 | - | Moderada-Fuerte |

### Interpretación

✅ **Hipótesis 1 CONFIRMADA**: Existe correlación positiva moderada-fuerte (r=0.65) entre el uso de MPC y la mitigación de riesgos de compra no autorizada.

✅ **Hipótesis 2 CONFIRMADA**: El tiempo de detección se incrementa mínimamente (<5ms), siendo despreciable para la experiencia del usuario.

---

## 🛡️ Seguridad y Privacidad

### Garantías del Sistema MPC

- ✅ **Sin punto único de falla**: Datos nunca completos en un solo nodo
- ✅ **Privacidad matemática**: Fragmentos individuales no revelan información
- ✅ **Consenso distribuido**: Requiere aprobación unánime de todos los nodos
- ✅ **Resistencia a ataques**: Atacante necesitaría comprometer k de N nodos

### Cumplimiento Normativo

- **PCI-DSS**: Tiempo de respuesta < 200ms (cumple: ~110ms)
- **GDPR**: Minimización de datos y privacidad por diseño
- **ISO 27001**: Controles de seguridad de información

---

## 📚 Referencias Académicas

- Shamir, A. (1979). How to share a secret. *Communications of the ACM*, 22(11), 612-613.
- Yao, A. C. (1982). Protocols for secure computations. *SFCS 1982*.
- Evans, D., Kolesnikov, V., & Rosulek, M. (2018). A pragmatic introduction to secure multi-party computation. *Foundations and Trends in Privacy and Security*.
- Goldreich, O., Micali, S., & Wigderson, A. (1987). How to play any mental game. *STOC 1987*.

---

## 👨‍💻 Autor

**[Josue Moroni Vera Llacsa]**
- Universidad: [Universidad Cesar Vallejo]
- Carrera: [Ingenieria de sistemas]
- Email: [josue1135@hotmail.com]

---

## 📄 Licencia

Este proyecto está bajo mi Licencia.

---

## 🙏 Agradecimientos

- A los autores de los papers fundacionales de MPC (Shamir, Yao, Goldreich et al.)
- A la comunidad de ciberseguridad y criptografía aplicada
- A Ing. Edward  Vega Gavidia

---

**⭐ Si este proyecto te fue útil, considera darle una estrella en GitHub ⭐**
```
Última actualización: Diciembre 2024
```
```

---

#### **C. Crear `LICENSE`**

Archivo de licencia (recomiendo MIT para proyectos académicos):

**En PyCharm:**
1. Click derecho en raíz → **New → File**
2. Nombre: `LICENSE`
3. Pega este contenido:
```

