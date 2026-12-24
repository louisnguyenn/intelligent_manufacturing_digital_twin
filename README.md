# Intelligent Manufacturing Digital Twin

An intelligent manufacturing simulation and digital twin platform for modelling, visualizing, monitoring, and optimizing industrial production systems, with a focus on industrial AI and Industry 4.0 technologies.

## Overview

The Intelligent Manufacturing Digital Twin project explores the integration of discrete-event simulation, industrial artificial intelligence, manufacturing analytics, and real-time visualization to develop intelligent virtual representations of manufacturing systems.

The project begins with a deterministic production simulation and will progressively evolve into an interactive digital twin capable of modelling complex manufacturing operations, analyzing operational performance, predicting equipment behaviour, and integrating with physical industrial systems.

## Manufacturing Visualization

The simulation generates interactive manufacturing Gantt charts using Pandas and Plotly, providing visibility into production sequencing, material flow, equipment behaviour, and manufacturing constraints.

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

Both visualizations support interactive zooming, panning, hover-based inspection, and legend-based filtering when opened locally.

## Production System

The current simulation models a four-station manufacturing line with configurable intermediate buffer capacities.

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

### Manufacturing Performance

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

## Project Objectives

- Develop a modular discrete-event manufacturing simulation engine.
- Model manufacturing machines, individual parts, buffers, and material flow.
- Analyze manufacturing performance through operational metrics and interactive visualizations.
- Develop a real-time 3D digital twin using web-based visualization technologies.
- Apply machine learning to predictive maintenance, anomaly detection, and production forecasting.
- Investigate intelligent production scheduling and optimization.
- Integrate industrial communication protocols and physical equipment telemetry.
- Explore robotic manufacturing integration through ROS 2.

## System Architecture

The architecture consists of the following implemented and planned components:

| Component | Responsibility | Status |
|---|---|---|
| Simulation Engine | Manufacturing processes, machine behaviour, and material flow | Implemented |
| Manufacturing Analytics | Operational metrics, production history, and bottleneck analysis | In Progress |
| Data Collection | Operation records, machine events, and state intervals | Implemented |
| Industrial AI | Predictive maintenance, anomaly detection, and intelligent optimization | Planned |
| Backend Services | Simulation management, APIs, and real-time data distribution | Planned |
| Digital Twin Interface | Interactive 3D visualization and manufacturing dashboards | Planned |
| Industrial Connectivity | Equipment telemetry, industrial protocols, and robotic integration | Planned |
| Physical Systems | Sensors, machines, controllers, and robotic equipment | Planned |

### Current Data Pipeline

```text
Discrete-Event Simulation
           |
           v
Manufacturing Event Collection
           |
           v
Data Processing and Analytics
           |
           v
Structured CSV Datasets
           |
           v
Interactive Plotly Visualizations
```

The simulation engine is decoupled from the analytics and visualization layers to support future integration with backend services, industrial communication protocols, machine learning pipelines, and real-time digital twin interfaces.

## Manufacturing Metrics

### Implemented Metrics

- Production throughput
- Machine cycle time
- Manufacturing lead time
- Machine utilization
- Completed manufacturing operations
- Final buffer occupancy
- Machine processing time
- Machine blocking time
- Machine starvation time
- Machine idle time
- Theoretical production capacity
- Bottleneck identification

### Planned Metrics

- Work in progress (WIP) tracking
- Time-weighted average buffer occupancy
- Inter-station waiting time
- Equipment availability
- Mean time between failures (MTBF)
- Mean time to repair (MTTR)
- First-pass yield
- Overall equipment effectiveness (OEE)

## Technology Stack

### Current Technologies

| Technology | Application |
|---|---|
| Python | Core simulation development |
| SimPy | Discrete-event simulation |
| NumPy and Pandas | Numerical computation and manufacturing data analysis |
| Plotly | Interactive Gantt charts and production analytics |
| Pytest | Automated verification |
| Git | Version control |

### Planned Technologies

| Technology | Application |
|---|---|
| FastAPI | Backend application services |
| WebSockets | Real-time simulation and telemetry updates |
| React and TypeScript | Web application development |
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
│       └── machine_state_gantt.png
├── src/
│   └── manufacturing_sim/
│       ├── entities.py
│       ├── machine.py
│       ├── single_machine.py
│       ├── multi_machine.py
│       ├── production_line.py
│       ├── analytics.py
│       ├── export.py
│       └── visualization.py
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

### Generating Visualizations

After running the production simulation:

```bash
PYTHONPATH=src python -m manufacturing_sim.visualization
```

Open the generated HTML files in a web browser to interact with the manufacturing timelines.

### Generated Data and Visualizations

| Output File | Description |
|---|---|
| `line_operations.csv` | Individual manufacturing operation records |
| `machine_events.csv` | Timestamped machine state transitions |
| `state_intervals.csv` | Reconstructed machine state intervals |
| `machine_state_gantt.html` | Interactive machine state timeline |
| `part_operation_gantt.html` | Interactive part operation timeline |

All generated files are stored in the `outputs/` directory.

### Running Tests

```bash
python -m pytest -q
```

## Industrial AI Research Directions

Future development will investigate:

- Equipment condition monitoring and predictive maintenance.
- Manufacturing process anomaly detection.
- Production throughput and equipment downtime forecasting.
- Process quality prediction.
- Data-driven simulation calibration.
- Intelligent production scheduling.
- Adaptive manufacturing decision-making.

## Project Status

This project is under active development.

The current implementation includes a modular discrete-event simulation engine, concurrent and sequential manufacturing processes, finite material buffers, machine state modelling, structured event logging, manufacturing performance analytics, and interactive production visualizations.

Industrial AI, real-time 3D visualization, industrial connectivity, and physical–virtual synchronization remain planned capabilities. The current system serves as the simulation and analytics foundation for a future connected intelligent manufacturing digital twin.

## Author

**Louis Nguyen**
