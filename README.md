# Intelligent Manufacturing Digital Twin

An intelligent manufacturing simulation and digital twin platform for modelling, visualizing, monitoring, and optimizing industrial production systems, with a focus on industrial AI and Industry 4.0 technologies.

## Overview

The Intelligent Manufacturing Digital Twin project explores the integration of discrete-event simulation, industrial artificial intelligence, manufacturing analytics, and real-time visualization to develop intelligent virtual representations of manufacturing systems.

The platform currently supports deterministic and stochastic manufacturing simulation, configurable production systems, structured manufacturing event collection, interactive analytics, automated experimentation, and simulation-based production optimization.

The project will progressively evolve into an interactive digital twin capable of predicting equipment behaviour, supporting intelligent manufacturing decisions, and integrating with physical industrial systems.

## Manufacturing Visualization

The simulation generates interactive manufacturing visualizations using pandas and Plotly, providing visibility into production sequencing, material flow, equipment behaviour, and manufacturing constraints.

### Part Operation Timeline

![Manufacturing Part Operation Timeline](docs/images/part_operation_gantt.png)

The part operation timeline tracks individual products throughout the manufacturing process, enabling analysis of:

- Concurrent and pipelined manufacturing operations
- Individual part traceability
- Inter-station waiting times
- Production sequencing and material flow
- Manufacturing bottlenecks

### Machine State Timeline

![Manufacturing Machine State Timeline](docs/images/machine_state_gantt.png)

The machine state timeline reconstructs equipment behaviour from timestamped manufacturing events, distinguishing between processing, blocking, starvation, and idle states.

This visualization enables the identification of upstream and downstream production constraints and opportunities for manufacturing system optimization.

### Manufacturing KPI Dashboard

![Manufacturing KPI Dashboard](docs/images/kpi_dashboard.png)

The manufacturing KPI dashboard provides an integrated view of production performance, including:

- Finished-product throughput
- Average manufacturing lead time
- Work in progress (WIP)
- Machine utilization and state distribution
- Cumulative production
- Individual product lead times
- Theoretical production capacity
- Bottleneck identification

### Buffer Sensitivity Analysis

![Manufacturing Buffer Sensitivity Analysis](docs/images/buffer_sensitivity.png)

The sensitivity analysis dashboard compares manufacturing performance across different buffer configurations, illustrating the relationships between buffer capacity, production throughput, manufacturing lead time, inventory accumulation, and equipment utilization.

## Production System

The current simulation models a four-station manufacturing line with configurable machine cycle times, intermediate buffer capacities, and processing time variability.

```text
Raw Materials
      |
      v
Primary Machining (25 s)
      |
   Buffer A
      |
      v
Secondary Machining (35 s)
      |
   Buffer B
      |
      v
Washing (20 s)
      |
   Buffer C
      |
      v
Quality Inspection (15 s)
      |
      v
Finished Products
```

Each manufacturing station operates concurrently within a shared discrete-event simulation environment. Individual parts are tracked throughout the production line, with machine operations, state transitions, and material flow recorded for subsequent analysis.

## Manufacturing Experiments and Optimization

### Finite Buffer Analysis

The following results were obtained from a 300-second deterministic simulation comparing unlimited intermediate buffers against buffers with a capacity of two parts.

| Manufacturing Metric | Unlimited Buffers | Finite Buffers |
|---|---:|---:|
| Finished Products | 6 | 6 |
| Throughput (parts/hr) | 72.00 | 72.00 |
| Average Lead Time (s) | 120.00 | 120.00 |
| Primary Machining Utilization | 100.00% | 91.67% |
| Secondary Machining Utilization | 91.67% | 91.67% |
| Primary Machining Blocking Time (s) | 0 | 25 |
| Final Buffer A Inventory | 4 | 2 |
| Final Work in Progress | 6 | 5 |

The finite-buffer experiment demonstrates a 50% reduction in final Buffer A inventory while maintaining equivalent finished-product throughput during the observation period.

### Automated Buffer Capacity Experiments

An automated experimentation framework evaluates manufacturing performance across configurable production scenarios through parameter sweeps and structured KPI extraction.

Eight buffer configurations were evaluated over individual eight-hour deterministic production shifts, representing a combined 64 hours of simulated manufacturing operations.

| Buffer Capacity | Throughput (parts/hr) | Average Lead Time (s) | Final WIP | CNC-01 Utilization |
|---:|---:|---:|---:|---:|
| 1 | 102.625 | 139.85 | 4 | 71.55% |
| 2 | 102.625 | 174.56 | 5 | 71.63% |
| 3 | 102.625 | 209.12 | 6 | 71.72% |
| 5 | 102.625 | 277.80 | 8 | 71.89% |
| 10 | 102.625 | 446.89 | 13 | 72.33% |
| 20 | 102.625 | 773.87 | 23 | 73.19% |
| 50 | 102.625 | 1665.28 | 53 | 75.80% |
| 100 | 102.625 | 2852.55 | 103 | 80.14% |

All eight configurations produced 821 finished products, demonstrating that increasing buffer capacity does not necessarily improve system-level throughput.

### Simulation-Based Optimization

A lexicographic optimization method ranks experimentally evaluated manufacturing configurations according to the following objectives:

1. Maximize production throughput.
2. Minimize average manufacturing lead time.
3. Minimize final work in progress.

Under the tested deterministic manufacturing conditions, a buffer capacity of one part was identified as the optimal evaluated configuration.

Compared with a buffer capacity of 100 parts, the selected configuration achieved:

| Optimization Metric | Result |
|---|---:|
| Average Lead Time Reduction | **95.10%** |
| Final WIP Reduction | **96.12%** |
| Production Throughput Maintained | **100%** |
| Finished Products | 821 |
| Optimal Evaluated Buffer Capacity | 1 |

These results demonstrate the importance of system-level manufacturing optimization rather than independently maximizing individual machine utilization.

The findings are specific to the simulated production system and deterministic operating assumptions.

### Stochastic Manufacturing Simulation

The simulation supports configurable processing time variability using positive-only normal sampling, with standard deviation determined by a coefficient of variation.

Independent, reproducibly seeded random number generators are assigned to individual manufacturing stations.

An initial stochastic experiment evaluated three eight-hour production shifts with a buffer capacity of one part and 10% nominal processing time variability.

| Configuration | Finished Products | Throughput (parts/hr) | Average Lead Time (s) |
|---|---:|---:|---:|
| Deterministic Baseline | 821 | 102.625 | 139.85 |
| Seed 42 | 821 | 102.625 | 139.78 |
| Seed 43 | 817 | 102.125 | 140.39 |
| Seed 44 | 818 | 102.250 | 140.12 |
| Stochastic Mean | 818.67 | 102.333 | 140.10 |

This initial experiment establishes a foundation for Monte Carlo simulation, statistical performance analysis, equipment reliability modelling, and synthetic industrial data generation.

The processing time distributions are illustrative and have not yet been calibrated against physical manufacturing data.

## Project Objectives

- Develop a modular discrete-event manufacturing simulation engine.
- Model manufacturing machines, individual parts, buffers, and material flow.
- Analyze manufacturing performance through operational metrics and interactive visualizations.
- Investigate manufacturing uncertainty through stochastic simulation and statistical experimentation.
- Develop simulation-based production optimization methods.
- Develop a real-time 3D digital twin using web-based visualization technologies.
- Apply machine learning to predictive maintenance, anomaly detection, and production forecasting.
- Integrate industrial communication protocols and physical equipment telemetry.
- Explore robotic manufacturing integration through ROS 2.

## System Architecture

The architecture consists of the following implemented and planned components:

| Component | Responsibility | Status |
|---|---|---|
| Simulation Engine | Manufacturing processes, machine behaviour, and material flow | Implemented |
| Stochastic Modelling | Processing time variability and reproducible random sampling | Implemented |
| Manufacturing Analytics | Operational metrics, production history, and bottleneck analysis | Implemented |
| Data Collection | Operation records, machine events, and state intervals | Implemented |
| Experimentation Engine | Automated parameter sweeps and manufacturing configuration evaluation | Implemented |
| Production Optimization | Sensitivity analysis and configuration ranking | Implemented |
| Manufacturing Visualization | Interactive Gantt charts and KPI dashboards | Implemented |
| Industrial AI | Predictive maintenance, anomaly detection, and intelligent optimization | Planned |
| Backend Services | Simulation management, APIs, and real-time data distribution | Planned |
| Digital Twin Interface | Interactive 3D manufacturing visualization | Planned |
| Industrial Connectivity | Equipment telemetry, industrial protocols, and robotic integration | Planned |
| Physical Systems | Sensors, machines, controllers, and robotic equipment | Planned |

### Current Data Pipeline

```text
Configurable Manufacturing Parameters
                  |
                  v
Deterministic / Stochastic Simulation
                  |
                  v
Manufacturing Event Collection
                  |
                  v
Data Processing and KPI Extraction
                  |
                  v
Structured Manufacturing Datasets
                  |
        +---------+---------+
        |                   |
        v                   v
Interactive Plotly     Automated Experiments
Visualizations         and Parameter Sweeps
                            |
                            v
                    Sensitivity Analysis
                            |
                            v
                    Production Optimization
```

The simulation engine is decoupled from the analytics and visualization layers to support future integration with backend services, industrial communication protocols, machine learning pipelines, and real-time digital twin interfaces.

## Manufacturing Metrics

### Implemented Metrics

- Production throughput
- Nominal and sampled machine cycle times
- Manufacturing lead time
- Machine utilization
- Completed manufacturing operations
- Cumulative production
- Final work in progress (WIP)
- Final buffer occupancy
- Machine processing time
- Machine blocking time
- Machine starvation time
- Machine idle time
- Machine state distribution
- Theoretical nominal production capacity
- Bottleneck identification based on nominal cycle times

### Planned Metrics

- Time-weighted average work in progress
- Time-weighted average buffer occupancy
- Inter-station waiting time
- Equipment availability
- Mean time between failures (MTBF)
- Mean time to repair (MTTR)
- First-pass yield
- Overall equipment effectiveness (OEE)
- Equipment health and degradation indicators

## Technology Stack

### Current Technologies

| Technology | Application |
|---|---|
| Python | Core simulation development |
| SimPy | Discrete-event simulation |
| NumPy and pandas | Numerical computation and manufacturing data analysis |
| Plotly | Interactive Gantt charts, KPI dashboards, and sensitivity analysis |
| Python Random and Statistics | Stochastic modelling and statistical analysis |
| Pytest | Automated verification |
| Git | Version control |

### Planned Technologies

| Technology | Application |
|---|---|
| FastAPI | Backend application services |
| WebSockets | Real-time simulation and telemetry updates |
| React and TypeScript | Digital twin interface development |
| Three.js | Interactive 3D digital twin visualization |
| Scikit-learn and PyTorch | Industrial machine learning |
| MQTT and OPC UA | Industrial communication |
| ROS 2 | Robotic manufacturing integration |
| PostgreSQL / TimescaleDB | Historical and time-series data storage |
| Docker | Application deployment and environment isolation |
| OR-Tools | Production scheduling and optimization |

## Project Structure

```text
intelligent_manufacturing_digital_twin/
├── docs/
│   └── images/
│       ├── part_operation_gantt.png
│       ├── machine_state_gantt.png
│       ├── kpi_dashboard.png
│       └── buffer_sensitivity.png
├── src/
│   └── manufacturing_sim/
│       ├── entities.py
│       ├── machine.py
│       ├── single_machine.py
│       ├── multi_machine.py
│       ├── production_line.py
│       ├── processing_time.py
│       ├── sample_processing_times.py
│       ├── stochastic_experiment.py
│       ├── analytics.py
│       ├── export.py
│       ├── visualization.py
│       ├── dashboard.py
│       ├── experiments.py
│       └── sensitivity.py
├── tests/
├── outputs/
├── requirements.txt
├── pyproject.toml
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.14 (current development environment)
- Git
- Linux or WSL recommended

### Environment Setup

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Running the Simulation

From the repository root:

```bash
PYTHONPATH=src python -m manufacturing_sim.production_line
```

### Example Output

```text
========== Line Summary ==========
Simulation duration: 300 s
Finished products: 6
Observed throughput: 72.00 parts/hr
Average lead time: 120.00 s
Bottleneck: CNC-02
Theoretical line capacity: 102.86 parts/hr

========== Machine Metrics ==========
CNC-01 | Operations: 11 | Utilization: 91.67%
CNC-02 | Operations: 7  | Utilization: 91.67%
WASH-01 | Operations: 7 | Utilization: 46.67%
QC-01 | Operations: 6   | Utilization: 33.33%

========== Buffer Inventory ==========
Buffer A: 2 parts
Buffer B: 0 parts
Buffer C: 0 parts
```

## Python Simulation API

The simulation engine exposes a configurable Python interface for programmatically evaluating manufacturing configurations.

```python
from manufacturing_sim.production_line import simulate

results = simulate(
    duration=28800,
    buffer_capacity=1,
    cycle_times=(25, 35, 20, 15),
    cycle_time_cv=0.1,
    seed=42,
    verbose=False
)
```

### Simulation Parameters

| Parameter | Description | Default |
|---|---|---|
| `duration` | Simulation observation period in seconds | Required |
| `buffer_capacity` | Capacity of each intermediate buffer | `2` |
| `cycle_times` | Nominal processing times for the four manufacturing stations | `(25, 35, 20, 15)` |
| `cycle_time_cv` | Nominal coefficient of variation for processing times | `0.0` |
| `seed` | Random seed for reproducible stochastic simulation | `None` |
| `verbose` | Enable or disable operation-level console logging | `True` |

A coefficient of variation of zero enables deterministic simulation. Positive values introduce stochastic processing time variability.

### Manufacturing Analytics API

```python
from manufacturing_sim.analytics import (
    calculate_production_kpis,
    calculate_machine_statistics
)

kpis = calculate_production_kpis(results)
machine_statistics = calculate_machine_statistics(results)

print(kpis)
print(machine_statistics)
```

The analytics interface provides reusable manufacturing performance calculations for dashboards, automated experiments, optimization algorithms, and future machine learning pipelines.

### Automated Experimentation API

```python
from manufacturing_sim.experiments import run_buffer_sweep

results = run_buffer_sweep(
    capacities=[1, 2, 3, 5, 10, 20, 50, 100],
    duration=28800
)

print(results)
```

The experimentation engine returns a pandas DataFrame containing manufacturing configuration parameters and corresponding performance metrics.

## Running Analytics and Experiments

### Manufacturing Gantt Charts

After running the production simulation:

```bash
PYTHONPATH=src python -m manufacturing_sim.visualization
```

### Manufacturing KPI Dashboard

```bash
PYTHONPATH=src python -m manufacturing_sim.dashboard
```

### Automated Buffer Experiments

```bash
PYTHONPATH=src python -m manufacturing_sim.experiments
```

### Sensitivity Analysis and Optimization

After generating the buffer experiment dataset:

```bash
PYTHONPATH=src python -m manufacturing_sim.sensitivity
```

### Processing Time Distribution Sampling

```bash
PYTHONPATH=src python -m manufacturing_sim.sample_processing_times
```

### Stochastic Manufacturing Experiments

```bash
PYTHONPATH=src python -m manufacturing_sim.stochastic_experiment
```

Open the generated HTML files in a web browser to interact with the manufacturing visualizations and analytics dashboards.

### Generated Data and Visualizations

| Output File | Description |
|---|---|
| `line_operations.csv` | Individual manufacturing operation records |
| `machine_events.csv` | Timestamped machine state transitions |
| `state_intervals.csv` | Reconstructed machine state intervals |
| `machine_state_gantt.html` | Interactive machine state timeline |
| `part_operation_gantt.html` | Interactive part operation timeline |
| `kpi_dashboard.html` | Integrated manufacturing performance dashboard |
| `buffer_experiments.csv` | Manufacturing configuration experiment dataset |
| `buffer_sensitivity.html` | Interactive buffer sensitivity analysis dashboard |

Generated files are stored in the `outputs/` directory.

### Running Tests

```bash
python -m pytest -q
```

## Industrial AI Research Directions

Future development will investigate:

- Equipment reliability and failure modelling.
- Progressive equipment degradation and synthetic sensor telemetry.
- Equipment condition monitoring and predictive maintenance.
- Manufacturing process anomaly detection.
- Production throughput and equipment downtime forecasting.
- Process quality prediction.
- Data-driven simulation calibration.
- Intelligent production scheduling.
- Adaptive manufacturing decision-making.

## Project Status

This project is under active development.

The current implementation includes a modular discrete-event simulation engine, concurrent and sequential manufacturing processes, finite material buffers, machine state modelling, structured event logging, manufacturing performance analytics, interactive production visualizations, automated manufacturing experiments, simulation-based optimization, and stochastic processing time modelling.

Current development focuses on statistical manufacturing experimentation, equipment reliability, progressive degradation, and synthetic industrial telemetry to establish the data foundation for industrial AI applications.

Real-time 3D visualization, industrial connectivity, machine learning integration, and physical–virtual synchronization remain planned capabilities. The current system serves as the simulation and analytics foundation for a future connected intelligent manufacturing digital twin.

## Author

**Louis Nguyen**
