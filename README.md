<div align="center">

<img width="1600" height="533" alt="WhatsApp Image 2026-11-30 at 09 44 38" src="https://github.com/user-attachments/assets/4996baed-7808-4ae8-a12a-fa9ba8dc1bf0" />

<br/>

# 🚌 Trans Fast.Inc

### Sistema ERP para la gestión, despacho y monitoreo del transporte público urbano

<br/>

![ERP](https://img.shields.io/badge/Tipo-Sistema_ERP-2EE6D6?style=for-the-badge&labelColor=0B1E2D)
![Django](https://img.shields.io/badge/Prototipo-Django-2EE6D6?style=for-the-badge&logo=django&logoColor=white&labelColor=0B1E2D)
![BD](https://img.shields.io/badge/Base_de_Datos-Relacional_Única-2EE6D6?style=for-the-badge&logo=databricks&logoColor=white&labelColor=0B1E2D)
![PUCE](https://img.shields.io/badge/PUCE-Ingeniería_en_Sistemas-2EE6D6?style=for-the-badge&labelColor=0B1E2D)

<br/>

**🛠️ Operaciones y Despacho** &nbsp;•&nbsp; **🔧 Mantenimiento** &nbsp;•&nbsp; **👥 Recursos Humanos**

<br/>

</div>

---

## 📑 Tabla de contenidos

| # | Sección |
|:-:|:--|
| 1.1 | [🎯 Problema, usuarios y necesidades de información](#-11-problema-usuarios-y-necesidades-de-información) |
| 1.2 | [🧩 Justificación de por qué es un ERP](#-12-justificación-de-por-qué-es-un-erp) |
| 1.3 | [🔗 Trazabilidad de un dato: TPS → MIS → DSS](#-13-trazabilidad-de-un-dato-tps--mis--dss) |
| 1.4 | [📊 Efectos demostrados en el prototipo y medición de impacto real](#-14-efectos-demostrados-en-el-prototipo-y-medición-de-impacto-real) |
| — | [👨‍💻 Equipo de desarrollo](#-equipo-de-desarrollo) |

---

<div align="center">

## 📘 1. Análisis del Sistema de Información y del ERP

</div>

---

## 🎯 1.1. Problema, usuarios y necesidades de información

### ⚠️ Problema de la empresa

> [!WARNING]
> En **Trans Fast.Inc**, la gestión **manual y aislada** de unidades, conductores y talleres provoca:
>
> - 🕒 **Salidas irregulares** de las unidades.
> - 🚌🚌 **Superposición de buses** en una misma ruta.
> - ⏳ **Largos tiempos de espera** para los pasajeros.
> - 🔧 **Fallas mecánicas en plena operación.**

### 👥 Usuarios y necesidades de información

| Usuario | Nivel | Necesidad de información |
|:--|:-:|:--|
| 🚦 **Despachador de Operaciones** | `Operativo` | Consultar en tiempo real qué unidades están mecánicamente aptas (`OPERATIVA`) y qué conductores tienen licencia vigente para asignar turnos y controlar frecuencias de salida. |
| 🔧 **Jefe de Mantenimiento / Mecánico** | `Operativo` | Registrar órdenes de trabajo preventivas y correctivas, actualizar el kilometraje y bloquear inmediatamente las unidades que entran al taller. |
| 🪪 **Coordinador de Recursos Humanos** | `Operativo` | Administrar el padrón de conductores y verificar la vigencia de sus licencias profesionales antes de habilitarlos para ruta. |
| 📈 **Gerente General / Jefe de Operaciones** | `Táctico` · `Estratégico` | Indicadores consolidados de disponibilidad de flota y cumplimiento de despachos (**MIS**), además de simular escenarios de reasignación de buses en horas pico (**DSS**). |

---

## 🧩 1.2. Justificación de por qué es un ERP

> [!NOTE]
> **Trans Fast.Inc** es un sistema ERP porque unifica los procesos de **Operaciones/Despacho**, **Mantenimiento** y **Recursos Humanos** sobre una **base de datos relacional única**.
>
> Elimina los silos de información (hojas de cálculo separadas) garantizando **integración interdepartamental en tiempo real**: cualquier transacción registrada en Mantenimiento o RRHH actualiza al instante las restricciones operativas disponibles en Despacho.

```mermaid
%%{init: {'theme':'base', 'themeVariables': {'primaryColor':'#0B1E2D','primaryTextColor':'#FFFFFF','primaryBorderColor':'#2EE6D6','lineColor':'#2EE6D6','fontFamily':'Segoe UI'}}}%%
flowchart LR
    RRHH["👥 Recursos Humanos<br/><i>Conductores y licencias</i>"]
    MANT["🔧 Mantenimiento<br/><i>Órdenes de trabajo</i>"]
    BD[("🗄️ Base de datos<br/>relacional única")]
    OPS["🚦 Operaciones / Despacho<br/><i>Turnos y frecuencias</i>"]

    RRHH -- "Licencia vigente" --> BD
    MANT -- "Estado de la unidad" --> BD
    BD -- "Restricciones en tiempo real" --> OPS

    style BD fill:#2EE6D6,stroke:#0B1E2D,color:#0B1E2D,stroke-width:2px
```

| ❌ Antes (sin ERP) | ✅ Con Trans Fast.Inc |
|:--|:--|
| Hojas de cálculo separadas por área | Una sola base de datos relacional |
| Información aislada en silos | Integración interdepartamental |
| Actualizaciones manuales y tardías | Restricciones actualizadas al instante |

---

## 🔗 1.3. Trazabilidad de un dato: TPS → MIS → DSS

Seguimos el dato **`estado_operativo`** de una Unidad de Transporte (por ejemplo, **`BUS-104`**) y su **`id_orden`** de mantenimiento:

```mermaid
%%{init: {'theme':'base', 'themeVariables': {'primaryColor':'#0B1E2D','primaryTextColor':'#FFFFFF','primaryBorderColor':'#2EE6D6','lineColor':'#2EE6D6','fontFamily':'Segoe UI'}}}%%
flowchart LR
    TPS["⚙️ TPS<br/>Nivel Operativo<br/><i>Registro de ORD-001</i>"]
    MIS["📊 MIS<br/>Nivel Gerencial<br/><i>Indicadores</i>"]
    DSS["🧠 DSS<br/>Apoyo a Decisiones<br/><i>Alternativas A vs. B</i>"]

    TPS ==> MIS ==> DSS
```

<details open>
<summary><b>⚙️ 1. Registro en el TPS (Nivel Operativo)</b></summary>

<br/>

El mecánico registra en el módulo de *Mantenimiento* una orden correctiva (**`ORD-001`**) para la unidad **`BUS-104`**. El TPS cambia automáticamente el estado de `BUS-104` a **`EN_TALLER`** y guarda la referencia de la orden que originó el bloqueo.

> [!CAUTION]
> Si en *Operaciones* se intenta despachar `BUS-104`, el sistema dispara una **excepción** y bloquea la transacción.

```mermaid
%%{init: {'theme':'base', 'themeVariables': {'primaryColor':'#0B1E2D','primaryTextColor':'#FFFFFF','primaryBorderColor':'#2EE6D6','lineColor':'#2EE6D6'}}}%%
stateDiagram-v2
    direction LR
    OPERATIVA --> EN_TALLER: Se registra ORD-001
    EN_TALLER --> OPERATIVA: Se cierra la orden
    EN_TALLER --> EN_TALLER: Intento de despacho ⛔ excepción
```

</details>

<details open>
<summary><b>📊 2. Uso en el MIS (Nivel Gerencial)</b></summary>

<br/>

El panel gerencial consulta los registros de `UnidadTransporte` y `Despacho` generados por el TPS para calcular automáticamente dos indicadores en un período determinado:

| Indicador | Fuente |
|:--|:--|
| 🚌 **Tasa de Disponibilidad de Flota (%)** | `UnidadTransporte` |
| ✅ **Porcentaje de Cumplimiento de Despachos Programados (%)** | `Despacho` |

</details>

<details open>
<summary><b>🧠 3. Uso en el DSS (Apoyo a Decisiones)</b></summary>

<br/>

Al detectar en el MIS que la disponibilidad bajó por tener unidades en taller, el gerente abre el módulo DSS. El sistema toma la cantidad real de unidades **`OPERATIVAS`** desde la base de datos y compara dos alternativas para cubrir la hora pico:

| 🅰️ Alternativa A | 🅱️ Alternativa B |
|:--:|:--:|
| Reasignar buses de rutas de baja demanda | Ajustar intervalos de frecuencia |

> [!TIP]
> El DSS permite **variar un supuesto** (como buses disponibles o demanda de pasajeros) para elegir la mejor opción.

</details>

---

## 📊 1.4. Efectos demostrados en el prototipo y medición de impacto real

### ✅ Efecto comprobado en el prototipo

> [!IMPORTANT]
> Se demuestra en **Django** que al registrar una orden correctiva abierta en *Mantenimiento*, la unidad queda **inmediatamente inhabilitada** en *Operaciones* con **trazabilidad exacta** hacia la orden que causó el bloqueo; al cerrar la orden, la unidad vuelve a quedar disponible.

```mermaid
%%{init: {'theme':'base', 'themeVariables': {'primaryColor':'#0B1E2D','primaryTextColor':'#FFFFFF','primaryBorderColor':'#2EE6D6','lineColor':'#2EE6D6','actorBkg':'#0B1E2D','actorTextColor':'#FFFFFF','actorBorder':'#2EE6D6','signalColor':'#2EE6D6','signalTextColor':'#2EE6D6','noteBkgColor':'#2EE6D6','noteTextColor':'#0B1E2D'}}}%%
sequenceDiagram
    participant M as 🔧 Mantenimiento
    participant BD as 🗄️ Base de datos
    participant O as 🚦 Operaciones
    M->>BD: Registra orden correctiva abierta
    BD-->>O: Unidad inhabilitada (con referencia a la orden)
    Note over O: ⛔ No se puede despachar
    M->>BD: Cierra la orden
    BD-->>O: Unidad disponible nuevamente
    Note over O: ✅ Lista para despacho
```

### 📏 Medición de impacto en la empresa real

Para evaluar el impacto tras implantar el ERP en *Trans Fast.Inc*, se medirían durante **3 meses**:

| Métrica | Descripción |
|:--|:--|
| 🚨 **Índice de incidentes mecánicos en ruta** | Fallas en vía antes vs. después del bloqueo automático. |
| ⏱️ **Intervalo promedio de paso entre buses** | Registrado mediante marcas de tiempo de despacho en terminal. |

---

## 👨‍💻 Equipo de desarrollo

<div align="center">

| 👤 Integrante | 🎓 Carrera |
|:--|:--|
| **Juan Diego Almeida Castro** | Ingeniería en Sistemas de la Información |
| **Alejandro Iván Calispa Carvajal** | Ingeniería en Sistemas de la Información |
| **Fausto David Chicaiza Vásquez** | Ingeniería en Sistemas de la Información |

<br/>

**Pontificia Universidad Católica del Ecuador**

</div>

---

<div align="center">

<sub>🚌 <b>Trans Fast.Inc</b> — Sistema ERP de Transporte · Proyecto Final</sub>

</div>

## 2. Modelado de Procesos (BPMN) y Modelo de Datos (3FN)

### 2.1. Diagrama de Procesos BPMN 2.0
<img width="1600" height="1193" alt="Diagrama BPMN Trans Fast.Inc" src="https://github.com/user-attachments/assets/877c0ef6-f307-4ca3-8292-58d28e9cd09d" />

### 2.2. Modelo de Datos Relacional Normalizado (3FN)
<img width="1600" height="1367" alt="Modelo de Datos 3FN Trans Fast.Inc" src="https://github.com/user-attachments/assets/81efcb63-1c3e-4800-9f4b-22d2779f653b" />


