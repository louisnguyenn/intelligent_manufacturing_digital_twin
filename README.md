# Intelligent Manufacturing Digital Twin

An AI-enabled manufacturing simulation and digital twin platform for modelling, visualizing, monitoring, and optimizing industrial production systems.

## Overview

The Intelligent Manufacturing Digital Twin project explores the integration of discrete-event simulation, industrial artificial intelligence, manufacturing analytics, and real-time visualization to develop intelligent virtual representations of manufacturing systems.

The project begins with a deterministic production simulation and will progressively evolve into an interactive digital twin capable of modelling complex manufacturing operations, analyzing operational performance, predicting equipment behaviour, and integrating with physical industrial systems.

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

The planned architecture consists of the following interconnected components:

| Component | Responsibility |
|---|---|
| Simulation Engine | Manufacturing processes, machine behaviour, and material flow |
| Manufacturing Analytics | Operational metrics, production history, and bottleneck analysis |
| Industrial AI | Predictive maintenance, anomaly detection, and intelligent optimization |
| Backend Services | Simulation management, APIs, and real-time data distribution |
| Digital Twin Interface | Interactive 3D visualization and manufacturing dashboards |
| Industrial Connectivity | Equipment telemetry, industrial protocols, and robotic integration |
| Physical Systems | Sensors, machines, controllers, and robotic equipment |

## Manufacturing Metrics

Planned manufacturing performance indicators include:

- Throughput
- Cycle time
- Manufacturing lead time
- Machine utilization
- Work in progress (WIP)
- Buffer occupancy
- Waiting time
- Machine starvation and blocking
- Equipment availability
- Mean time between failures (MTBF)
- Mean time to repair (MTTR)
- First-pass yield
- Overall equipment effectiveness (OEE)

## Technology Stack

| Technology | Application |
|---|---|
| Python | Core simulation development |
| SimPy | Discrete-event simulation |
| Pytest | Automated verification |
| Git | Version control |
| NumPy and Pandas | Numerical computation and manufacturing data analysis |
| Plotly | Interactive charts and production analytics |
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
PYTHONPATH=src python -m manufacturing_sim.single_machine
```

### Example Output

```text
[  0 s] Started part 1
[ 25 s] Completed part 1
[ 25 s] Started part 2
[ 50 s] Completed part 2
[ 50 s] Started part 3
[ 75 s] Completed part 3
[ 75 s] Started part 4
[100 s] Completed part 4

========== Part History ==========
Part 1 | Created: 0 s | Completed: 25 s | Lead time: 25 s
Part 2 | Created: 25 s | Completed: 50 s | Lead time: 25 s
Part 3 | Created: 50 s | Completed: 75 s | Lead time: 25 s
Part 4 | Created: 75 s | Completed: 100 s | Lead time: 25 s
```

### Running Tests

```bash
python -m pytest -v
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

This project is under active development. The current implementation focuses on deterministic manufacturing simulation and individual part modelling. Industrial AI, real-time visualization, industrial connectivity, and physical digital twin integration are planned future capabilities.

## Author

**Louis Nguyen**
