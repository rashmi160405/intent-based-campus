
# INTENT-BASED CAMPUS LAN MANAGEMENT SYSTEM
## Complete Project Documentation

---

# 1. PROJECT TITLE

## Intent-Based Campus LAN Management System

---

# 2. PROJECT OVERVIEW

The Intent-Based Campus LAN Management System is a network automation project that allows a user to provide a campus networking requirement in natural language.

Instead of manually entering device-specific configuration commands, the user provides an intent such as:

"Configure GigabitEthernet2 as the STUDENT campus interface"

The system interprets the intent, creates a structured network plan, generates NETCONF XML, sends the configuration to a Cisco Catalyst 8000V device, verifies the configuration, records the result, and displays monitoring information through a dashboard.

The project combines:

- Natural-language intent processing
- Network automation
- YANG-based network modelling
- NETCONF
- Cisco IOS-XE
- FastAPI
- Prometheus
- Web-based monitoring
- Intent history and verification

---

# 3. MAIN OBJECTIVE

The main objective of the project is to demonstrate an Intent-Based Networking workflow where:

User Intent
    ↓
Intent Understanding
    ↓
Network Planning
    ↓
Configuration Generation
    ↓
NETCONF Provisioning
    ↓
Configuration Verification
    ↓
Monitoring and History

The system reduces the need for users to manually write low-level network configuration commands.

---

# 4. COMPLETE PROJECT STRUCTURE

```text
intent-based-campus/
│
├── app/
│   ├── __init__.py
│   ├── apply_interface.py
│   ├── config.py
│   ├── intent_history.py
│   ├── intent_parser.py
│   ├── main.py
│   ├── metrics_api.py
│   ├── metrics.py
│   ├── netconf_manager.py
│   ├── netconf_xml_generator.py
│   └── yang_generator.py
│
├── prometheus/
│   └── prometheus.yml
│
├── prometheus_data/
│
├── tests/
│
├── venv/
│
├── requirements.txt
├── intent_history.json
├── latest_intent.txt
└── PROJECT_DOCUMENTATION.md

TECHNOLOGIES USED:

| Technology     | Function                        |
| -------------- | ------------------------------- |
| Python         | Main programming language       |
| ncclient       | NETCONF client library          |
| NETCONF        | Network configuration protocol  |
| YANG           | Network data modelling          |
| Cisco IOS-XE   | Network device operating system |
| Catalyst 8000V | Network device used for testing |
| FastAPI        | API and dashboard backend       |
| Uvicorn        | ASGI server for FastAPI         |
| Prometheus     | Monitoring and metrics          |
| HTML           | Dashboard structure             |
| CSS            | Dashboard styling               |
| JavaScript     | Dashboard interaction           |
| Ubuntu WSL2    | Development environment         |
| VS Code        | Development environment         |



| File                       | Function                                         |
| -------------------------- | ------------------------------------------------ |
| `__init__.py`              | Makes the app directory a Python package         |
| `main.py`                  | Controls the complete intent-processing workflow |
| `intent_parser.py`         | Converts natural language into structured intent |
| `yang_generator.py`        | Converts intent into a network plan              |
| `netconf_xml_generator.py` | Generates NETCONF XML                            |
| `apply_interface.py`       | Applies and verifies interface configuration     |
| `netconf_manager.py`       | Tests NETCONF connection and capabilities        |
| `config.py`                | Stores application configuration settings        |
| `intent_history.py`        | Records network intent results                   |
| `metrics.py`               | Defines Prometheus monitoring counters           |
| `metrics_api.py`           | Provides FastAPI APIs and dashboard              |
| `prometheus.yml`           | Configures Prometheus monitoring targets         |
| `intent_history.json`      | Stores intent execution history                  |
| `latest_intent.txt`        | Stores latest successful configuration           |
| `requirements.txt`         | Lists Python dependencies                        |
| `tests/`                   | Stores project tests                             |
| `prometheus_data/`         | Stores Prometheus multiprocess metric data       |
| `venv/`                    | Python virtual environment                       |
| `PROJECT_DOCUMENTATION.md` | Complete project documentation                   |
