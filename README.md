<div align="center">

<img width="1600" height="533" alt="WhatsApp Image 2026-11-30 at 09 44 38" src="https://github.com/user-attachments/assets/4996baed-7808-4ae8-a12a-fa9ba8dc1bf0" />

<br/>

# 🚌 Trans Fast.Inc

### Sistema ERP para la gestión, despacho y monitoreo del transporte público urbano

<br/>

[![ERP](https://img.shields.io/badge/Tipo-Sistema_ERP-2EE6D6?style=for-the-badge&labelColor=0B1E2D)](#-12-justificación-de-por-qué-es-un-erp)
[![Django](https://img.shields.io/badge/Prototipo-Django-2EE6D6?style=for-the-badge&logo=django&logoColor=white&labelColor=0B1E2D)](https://www.djangoproject.com/)
[![BD](https://img.shields.io/badge/Base_de_Datos-MongoDB-2EE6D6?style=for-the-badge&logo=mongodb&logoColor=white&labelColor=0B1E2D)](https://www.mongodb.com/)
[![PUCE](https://img.shields.io/badge/PUCE-Ingeniería_en_Sistemas-2EE6D6?style=for-the-badge&labelColor=0B1E2D)](https://www.puce.edu.ec/)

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
| — | [🤝 Equipo de desarrollo](#-equipo-de-desarrollo) |
| 2 | [🧬 Modelado de procesos (BPMN) y modelo de datos (3FN)](#2-modelado-de-procesos-bpmn-y-modelo-de-datos-3fn) |
| 3 | [📦 Manual de instalación y uso](#-3-manual-de-instalación-y-uso) |
| 4 | [🧪 Pruebas: caso válido y excepción](#-4-pruebas-caso-válido-y-excepción) |
| 5 | [📊 Indicadores gerenciales (MIS) y simulador (DSS)](#-5-indicadores-gerenciales-mis-y-simulador-dss) |
| 6 | [📁 Estructura del proyecto y persistencia](#-6-estructura-del-proyecto-y-persistencia) |
| 7 | [👥 Gestión del equipo](#-7-gestión-del-equipo) |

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
> **Trans Fast.Inc** es un sistema ERP porque unifica los procesos de **Operaciones/Despacho**, **Mantenimiento** y **Recursos Humanos** sobre una **base de datos única (MongoDB)**.
>
> Elimina los silos de información (hojas de cálculo separadas) garantizando **integración interdepartamental en tiempo real**: cualquier transacción registrada en Mantenimiento o RRHH actualiza al instante las restricciones operativas disponibles en Despacho.

```mermaid
%%{init: {'theme':'base', 'themeVariables': {'primaryColor':'#0B1E2D','primaryTextColor':'#FFFFFF','primaryBorderColor':'#2EE6D6','lineColor':'#2EE6D6','fontFamily':'Segoe UI'}}}%%
flowchart LR
    RRHH["👥 Recursos Humanos<br/><i>Conductores y licencias</i>"]
    MANT["🔧 Mantenimiento<br/><i>Órdenes de trabajo</i>"]
    BD[("🗄️ Base de datos<br/>única (MongoDB)")]
    OPS["🚦 Operaciones / Despacho<br/><i>Turnos y frecuencias</i>"]

    RRHH -- "Licencia vigente" --> BD
    MANT -- "Estado de la unidad" --> BD
    BD -- "Restricciones en tiempo real" --> OPS

    style BD fill:#2EE6D6,stroke:#0B1E2D,color:#0B1E2D,stroke-width:2px
```

| ❌ Antes (sin ERP) | ✅ Con Trans Fast.Inc |
|:--|:--|
| Hojas de cálculo separadas por área | Una sola base de datos compartida (MongoDB) |
| Información aislada en silos | Integración interdepartamental |
| Actualizaciones manuales y tardías | Restricciones actualizadas al instante |

---

## 🔗 1.3. Trazabilidad de un dato: TPS → MIS → DSS

Seguimos el dato **`estado_operativo`** de una Unidad de Transporte (por ejemplo, **`Disco 104`**, placa `PBA-1044`) y su **`id_orden`** de mantenimiento:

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

El mecánico registra en el módulo de *Mantenimiento* una orden correctiva (**`ORD-001`**) para la unidad **`Disco 104`**. El TPS cambia automáticamente el estado de `Disco 104` a **`EN_TALLER`** y guarda la referencia de la orden que originó el bloqueo.

> [!CAUTION]
> Si en *Operaciones* se intenta despachar `Disco 104`, el sistema dispara una **excepción** y bloquea la transacción.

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

Para evaluar el impacto tras implantar el ERP en *Trans Fast.Inc*, se medirían durante **3 meses** estas dos métricas, comparándolas contra los **3 meses previos** a la implantación (línea base):

| Métrica | Fórmula | Línea base | Meta propuesta |
|:--|:--|:--|:--|
| 🚨 **Índice de incidentes mecánicos en ruta** | Fallas en vía ÷ Total de despachos del mes × 100 | Promedio mensual de los 3 meses previos, tomado de los reportes manuales del taller | Reducir el índice en al menos 30 % respecto a la línea base |
| ⏱️ **Intervalo promedio de paso entre buses** | Promedio de minutos entre dos salidas consecutivas de la misma ruta (marcas de tiempo de despacho) | Promedio de los 3 meses previos, registrado en terminal | Que el intervalo real no supere en más de 10 % la frecuencia programada de cada ruta |

---

## 🤝 Equipo de desarrollo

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

---

## 📦 3. Manual de instalación y uso

### 3.1. Requisitos
- Python 3.12 o superior
- Git
- MongoDB Community Server 7.0 o superior, ejecutándose en `localhost:27017` (opcional: MongoDB Compass para ver los datos)
- Navegador web (Chrome o Edge)

### 3.2. Instalación y ejecución

**Paso 1. Comprobar que MongoDB esté encendido.** Con MongoDB Community Server instalado como servicio (opción por defecto del instalador), arranca solo con Windows. Para verificarlo, abrir una terminal y ejecutar:

```bash
Test-NetConnection -ComputerName localhost -Port 27017
```

El resultado debe indicar `TcpTestSucceeded : True`. Si dice `False`, MongoDB no está instalado o está apagado.

**Paso 2. Obtener el código** (una de las dos opciones):

- **Opción A, con Git:**

```bash
git clone https://github.com/Ale-ProgSki67/trans-fast-erp.git
cd trans-fast-erp
```

- **Opción B, con el ZIP de GitHub** (botón verde **Code** → **Download ZIP**): descomprimir y abrir la terminal en la carpeta que contiene el archivo `manage.py` (normalmente `trans-fast-erp-main`).

**Paso 3. Crear el entorno e iniciar el sistema**, desde la carpeta que contiene `manage.py`:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py cargar_datos_prueba
python manage.py runserver
```

Cuando aparezca `Starting development server at http://127.0.0.1:8000/`, abrir esa dirección en el navegador. No cerrar la terminal mientras se usa el sistema.

- En Linux/macOS, la activación es `source .venv/bin/activate`.
- Si PowerShell bloquea la activación, usar el terminal **Command Prompt (cmd)**.
- La base de datos `transfast_erp` se crea en MongoDB al ejecutar `migrate` y se llena con `cargar_datos_prueba`. Se puede revisar en MongoDB Compass.

### 3.3. Direcciones del sistema

| Módulo | URL | Función |
|---|---|---|
| Taller y Mantenimiento (TPS) | `/mantenimiento/` | Abre y cierra órdenes de trabajo; bloquea y libera unidades |
| Operaciones y Despacho (TPS) | `/operaciones/` | Registra despachos, rutas y conductores con licencia; valida y rechaza |
| Panel Gerencial (MIS) | `/gerencial/` | Dos indicadores con fórmula, período y pregunta de gestión |
| Simulador DSS | `/gerencial/simulador/` | Compara dos alternativas para la hora pico y permite variar supuestos |
| Administrador de Django | `/admin/` | Usuarios y permisos de Django; requiere `python manage.py createsuperuser` |

### 3.4. Datos de prueba (`python manage.py cargar_datos_prueba`)

El comando es idempotente: se puede ejecutar varias veces sin duplicar datos.

| Tipo | Datos cargados |
|---|---|
| Unidades | Disco 101, 102 y 103 **OPERATIVAS**; Disco 104 **EN_TALLER**, bloqueada por la orden ORD-001 |
| Conductores | Juan Pérez y Carlos Andrade (**válidos**); María López (**licencia vencida**); Pedro Guamán (**INACTIVO**) |
| Rutas | R-01 (350 pas/h, cada 8 min), R-02 (180 pas/h, cada 12 min), R-03 (120 pas/h, cada 15 min) |

### 3.5. Reglas de negocio integradas

1. **Mantenimiento → Operaciones:** al abrir una orden, la unidad pasa a `EN_TALLER` y guarda la relación `orden_bloqueo` (FK a la orden de mantenimiento); al cerrarla vuelve a `OPERATIVA`.
2. **RRHH → Operaciones:** el conductor debe estar `ACTIVO` y tener una licencia con vencimiento posterior o igual a la fecha del despacho.
3. **Excepción:** si falla cualquier regla, el despacho se registra como `RECHAZADO` y se muestra una alerta con el motivo y el ID de la orden de taller.
4. **Trazabilidad:** cada despacho rechazado guarda en la base de datos su `motivo_rechazo` y la `orden_relacionada` que lo causó, visibles en el Historial de Despachos.

---

## 🧪 4. Pruebas: caso válido y excepción

Partir de una base recién cargada (para reiniciar: eliminar la base `transfast_erp` desde MongoDB Compass, ejecutar `python manage.py migrate` y luego `python manage.py cargar_datos_prueba`). Ejecutar en este orden, en `/operaciones/` salvo que se indique otra dirección.

| N.º | Prueba | Datos | Resultado esperado |
|---|---|---|---|
| CP-01 | **Caso válido** | R-01, Disco 101, Pérez Juan | Alerta verde: despacho **PROGRAMADO**. Al presionar **Confirmar salida** pasa a **COMPLETADO** |
| CP-02 | **Excepción: unidad en taller** | R-01, Disco 104, Andrade Carlos | Alerta roja: **RECHAZADO** por la orden de mantenimiento **ORD-001** |
| CP-03 | **Excepción: licencia vencida** | R-02, Disco 102, López María | Alerta roja: licencia **VENCIDA** |
| CP-04 | **Excepción: conductor inactivo** | R-03, Disco 103, Guamán Pedro | Alerta roja: el conductor figura como **INACTIVO** |
| CP-05 | **Panel MIS** (`/gerencial/`) | Después de CP-01 a CP-04 | Disponibilidad de flota **75,0 %** (3 de 4 unidades); cumplimiento de despachos **25,0 %** (1 completado de 4) |
| CP-06 | **Simulador DSS** (`/gerencial/simulador/`) | R-01 con datos reales | Capacidad actual 315 pas/h, déficit 35; ambas alternativas cubren la demanda y se recomienda la **B** |
| CP-06b | **Variar un supuesto** | Buses en reserva = 0 | La recomendación cambia a la **Alternativa A** |
| CP-06c | **Variar la demanda** | Demanda pico = 500 | Ninguna alternativa cubre toda la demanda; la mejor es la **B** (88,2 %) |
| CP-07 | **Ciclo con Mantenimiento** (`/mantenimiento/`) | Abrir orden para el Disco 101 | Alerta amarilla de bloqueo. Un despacho con el Disco 101 se rechaza por **ORD-002**. Al presionar **Cerrar y Liberar** (alerta verde), el despacho vuelve a aceptarse |
| CP-08 | **Validación de formularios** | Descripción de falla solo con espacios | Alerta roja y no se crea ninguna orden |

---

## 📊 5. Indicadores gerenciales (MIS) y simulador (DSS)

### 5.1. Indicadores del Panel Gerencial

| Indicador | Fórmula | Período | Pregunta de gestión |
|---|---|---|---|
| **Tasa de Disponibilidad de Flota** | Unidades OPERATIVAS ÷ Total de unidades × 100 | Corte actual | ¿Tenemos buses aptos para cubrir la operación y la hora pico? |
| **Cumplimiento de Despachos Programados** | Despachos COMPLETADOS ÷ Total de despachos del período × 100 | Rango de fechas elegible (por defecto, 30 días) | ¿Cumplimos los horarios o las excepciones nos están frenando? |

Semáforo: verde ≥ 90 %, amarillo 70–89 %, rojo < 70 %.

### 5.2. Simulador de apoyo a decisiones

Compara dos alternativas para cubrir la demanda de la hora pico de una ruta, con datos reales (demanda y frecuencia de cada ruta, unidades operativas y capacidad promedio de los buses):

- **Alternativa A:** reasignar buses de rutas de baja demanda (usa el excedente real de las otras rutas).
- **Alternativa B:** ajustar los intervalos de frecuencia usando buses en reserva.

**Supuestos variables:** demanda pico, buses en reserva e intervalo mínimo seguro. **Supuesto fijo:** cada bus adicional aporta una salida en la hora pico.

**Regla de decisión:** se elige la alternativa que cubre toda la demanda; si ambas cubren, se prefiere la B porque no quita servicio a otras rutas; si ninguna cubre, se elige la de mayor cobertura.

---

## 📁 6. Estructura del proyecto y persistencia

```text
trans-fast-erp/
├── core/            # catálogos compartidos (unidades, conductores, licencias), Panel MIS y Simulador DSS
│   ├── management/commands/cargar_datos_prueba.py
│   ├── views.py     # Panel Gerencial (MIS)
│   └── views_dss.py # Simulador DSS
├── mantenimiento/   # órdenes de trabajo y bloqueo de unidades (TPS)
├── operaciones/     # rutas, paradas y despachos con validación (TPS)
├── mongo_migrations/ # migraciones de admin, auth y contenttypes adaptadas a MongoDB
├── templates/       # base.html y plantillas por módulo
├── transfast_erp/   # configuración del proyecto
├── requirements.txt
└── manage.py
```

**Persistencia:** **MongoDB** desde Django mediante el backend oficial `django-mongodb-backend` (base `transfast_erp`). Las 14 entidades del apartado 2.2 se guardan como colecciones; las claves primarias son `ObjectId` y las relaciones entre módulos se mantienen con `ForeignKey`. Las órdenes y los despachos conservan un número correlativo legible (`ORD-001`, `DESP-001`) para la trazabilidad.

---

## 👥 7. Gestión del equipo

### 7.1. Organización del trabajo

- Tablero Kanban **Gestión ERP - Trans Fast.Inc** en GitHub Projects, con un Issue por tarea asignado a su responsable.
- Una rama `feature/*` o `fix/*` por tarea, integrada a `main` mediante Pull Requests con `Closes #N`.

### 7.2. Registro del equipo

| Integrante | Rol | Tareas asignadas (Issues) | Aporte realizado | Evidencia |
|---|---|---|---|---|
| **Alejandro Iván Calispa Carvajal** ([@Ale-ProgSki67](https://github.com/Ale-ProgSki67)) | Administrador | #2 Análisis del SI · #3 BPMN y modelo de datos · #5 Operaciones/Despacho; administración del tablero e integración de PR | Redactó el análisis del SI y la trazabilidad TPS → MIS → DSS; publicó los diagramas BPMN y 3FN; implementó Operaciones/Despacho con la regla de bloqueo; integró en el repositorio el Panel MIS, el Simulador DSS, la interfaz unificada, los datos de prueba y el manual del README | [Commits](https://github.com/Ale-ProgSki67/trans-fast-erp/commits?author=Ale-ProgSki67) · PR [#11](https://github.com/Ale-ProgSki67/trans-fast-erp/pull/11)–[#16](https://github.com/Ale-ProgSki67/trans-fast-erp/pull/16) |
| **Fausto David Chicaiza Vásquez** ([@DarkSoft04](https://github.com/DarkSoft04)) | Desarrollador | #4 Django base y Mantenimiento · #5 Operaciones/Despacho · #6 Panel MIS · #7 Simulador DSS | Configuró el proyecto Django, creó los 14 modelos en 3FN e implementó el módulo de Mantenimiento con el bloqueo automático de unidades | [Commits](https://github.com/Ale-ProgSki67/trans-fast-erp/commits?author=DarkSoft04) · PR [#10](https://github.com/Ale-ProgSki67/trans-fast-erp/pull/10) |
| **Juan Diego Almeida Castro** ([@Arrozito-code](https://github.com/Arrozito-code)) | Asegurador de Calidad (QA) | #3 BPMN y modelo de datos · #8 Interfaz y alertas · #9 Datos de prueba y manual | Revisó el prototipo contra la rúbrica; agregó la trazabilidad de despachos rechazados (FK a la orden de bloqueo, `motivo_rechazo` y `orden_relacionada`); corrigió la alerta al abrir una orden y la codificación de `requirements.txt`; actualizó el README | [Commits](https://github.com/Ale-ProgSki67/trans-fast-erp/commits?author=Arrozito-code) · PR [#17](https://github.com/Ale-ProgSki67/trans-fast-erp/pull/17) |

### 7.3. Revisión e integración del trabajo

1. Cada tarea se registró como Issue en el tablero Kanban, con su responsable asignado, y se desarrolló en su propia rama.
2. Antes de integrar, se probó localmente partiendo de una base nueva (`migrate` + `cargar_datos_prueba`) y ejecutando los casos de prueba del apartado 4 (caso válido y excepciones).
3. Los cambios se integraron a `main` mediante Pull Requests. En la revisión de QA se detectó que el motivo del rechazo no quedaba guardado en la base de datos; la corrección se entregó en el PR #17, creado por Juan Diego e integrado por Alejandro.
4. Después de cada integración, el equipo actualizó su copia local con `git pull` y volvió a verificar el flujo Mantenimiento → Operaciones → MIS → DSS.
