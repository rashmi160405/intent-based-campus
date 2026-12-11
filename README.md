
# Intent-Based Networking for Campus LAN

An automated campus network management system that interprets natural-language requests, identifies campus user roles, selects role-specific network policies, applies supported configurations through NETCONF, verifies the results, and displays monitoring information through a web dashboard.

---

## 1. Project Overview

Traditional network management often requires administrators to manually enter device-specific commands to configure network interfaces and manage network resources.

This project introduces an **Intent-Based Networking approach** in which users can express network requirements using simple natural-language instructions.

The system processes the request, identifies the intended campus group, selects the corresponding network policy, generates a structured network plan, and applies the supported configuration to a Cisco Catalyst 8000V device using NETCONF.

After configuration, the system performs read-back verification, records the execution result, collects monitoring metrics, and displays the information through a FastAPI dashboard.

### Key Highlight

The system differentiates four campus groups:

- FACULTY
- LAB
- STUDENT
- GUEST

Each group has its own predefined network-policy parameters based on its requirements.

---

## 2. Project Objectives

- Accept network requirements in natural language.
- Identify the requested network operation and interface.
- Differentiate Faculty, Lab, Student, and Guest users.
- Associate each campus role with a predefined network policy.
- Generate a structured network configuration plan.
- Generate NETCONF XML for supported configuration operations.
- Apply configurations to a Cisco network device.
- Verify the applied configuration through read-back operations.
- Maintain a history of successful and failed requests.
- Monitor application activity using Prometheus.
- Display network information and monitoring metrics through a web dashboard.

---

## 3. System Architecture

The project follows a modular architecture in which each component performs a specific responsibility.

```mermaid
flowchart TD
    A["User: Natural Language Intent"] --> B["Intent Parser"]
    B --> C["Role Identification"]
    C --> D["Role Policy"]
    D --> E["Network Planner"]
    E --> F["NETCONF XML Generator"]
    F --> G["NETCONF Configuration"]
    G --> H["Cisco Catalyst 8000V"]
    H --> I["Read-Back Verification"]
    I --> J["Intent History"]
    I --> K["Prometheus Metrics"]
    J --> L["FastAPI Dashboard"]
    K --> L
```

### Architecture Explanation

1. **User Input:** The user provides a network requirement in natural language.
2. **Intent Parser:** Identifies the requested interface and campus role.
3. **Role Identification:** Determines whether the request belongs to Faculty, Lab, Student, or Guest.
4. **Role Policy:** Retrieves the predefined policy parameters for the identified role.
5. **Network Planner:** Generates a structured network plan.
6. **NETCONF XML Generator:** Creates the XML configuration for the supported operation.
7. **NETCONF Configuration:** Sends the configuration to the network device.
8. **Cisco Catalyst 8000V:** Receives the configuration.
9. **Read-Back Verification:** Checks whether the expected configuration exists.
10. **Monitoring and Dashboard:** Records execution details and displays the results.

---

## 4. Role-Based Campus Network Differentiation

One of the major enhancements in this project is the introduction of role-based network policy differentiation.

Instead of treating every campus user equally, the system identifies the user's group and associates it with a corresponding policy.

### Campus Role Policy Matrix

| Parameter | FACULTY | LAB | STUDENT | GUEST |
|---|---|---|---|---|
| Priority | HIGH | HIGH | MEDIUM | LOW |
| Bandwidth | HIGH | HIGH | MEDIUM | LOW |
| Security Level | HIGH | HIGH | MEDIUM | MEDIUM |
| Internet Access | FULL | FULL | FULL | INTERNET ONLY |
| Internal Access | FULL | LAB RESOURCES | LIMITED | NONE |
| Network Purpose | Staff and Academic Activities | Practical and Laboratory Activities | Academic Activities | Visitor Access |

### FACULTY
Designed for staff and academic activities, with high-priority policy parameters and full internal access.

### LAB
Designed for practical and laboratory activities, with high-priority policy parameters and access associated with laboratory resources.

### STUDENT
Designed for academic activities, with medium-priority policy parameters and limited internal access.

### GUEST
Designed for visitors, with low-priority policy parameters and an internet-only access profile.

**Important:** These parameters currently represent the role-policy and decision layer of the application. They are not claimed to be physically enforced as bandwidth limits, ACLs, or access restrictions on the Cisco device. The currently demonstrated device configuration is interface configuration through NETCONF.

---

## 5. Example Network Intent

A user can provide a request such as:

```text
Configure GigabitEthernet2 as the STUDENT campus interface
```

The system identifies:

```text
Action       : configure_interface
Interface    : GigabitEthernet2
Campus Role  : STUDENT
```

It then retrieves the Student policy and generates the corresponding network plan.

The same workflow supports the other campus roles:

```text
Configure GigabitEthernet2 as the FACULTY campus interface

Configure GigabitEthernet2 as the LAB campus interface

Configure GigabitEthernet2 as the GUEST campus interface
```

---

## 6. End-to-End Workflow

```mermaid
flowchart TD
    A["Enter Network Request"] --> B["Understand the Request"]
    B --> C["Identify Campus Group"]
    C --> D["Select Role Policy"]
    D --> E["Prepare Network Settings"]
    E --> F["Display Configuration for Confirmation"]
    F --> G["Apply Configuration"]
    G --> H["Check Applied Configuration"]
    H --> I["Record Execution Result"]
    I --> J["Display Results on Dashboard"]
```

The workflow follows:

**Intent → Understand → Identify Role → Select Policy → Plan → Configure → Verify → Monitor**

---

## 7. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main application development |
| FastAPI | Dashboard and API development |
| Uvicorn | Runs the FastAPI application |
| ncclient | NETCONF communication |
| NETCONF | Programmatic network configuration |
| YANG | Network data modelling context |
| Cisco IOS XE | Device operating system |
| Cisco Catalyst 8000V | Network device used for testing |
| Prometheus | Application metrics and monitoring |
| HTML | Dashboard structure |
| CSS | Dashboard styling |
| JavaScript | Dashboard interactions |
| Ubuntu | Development environment |
| WSL2 | Ubuntu environment on Windows |
| VS Code | Development editor |

---

## 8. Project Directory Structure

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
│   ├── metrics.py
│   ├── metrics_api.py
│   ├── netconf_manager.py
│   ├── netconf_xml_generator.py
│   ├── role_policy.py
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
├── README.md
├── requirements.txt
└── .gitignore
```

### Description of Important Files

| File | Responsibility |
|---|---|
| `main.py` | Controls the complete intent-processing workflow. |
| `intent_parser.py` | Parses natural-language network requests. |
| `role_policy.py` | Defines policies for Faculty, Lab, Student, and Guest. |
| `yang_generator.py` | Generates the structured network plan. |
| `netconf_xml_generator.py` | Generates NETCONF XML configuration. |
| `apply_interface.py` | Applies interface configuration and performs read-back verification. |
| `netconf_manager.py` | Provides a standalone NETCONF connectivity utility. |
| `intent_history.py` | Records successful and failed intent requests. |
| `metrics.py` | Defines Prometheus monitoring counters. |
| `metrics_api.py` | Provides FastAPI endpoints and the monitoring dashboard. |
| `config.py` | Holds project configuration settings. |
| `prometheus.yml` | Defines Prometheus scrape configuration. |
| `requirements.txt` | Lists Python dependencies. |
| `.gitignore` | Excludes unnecessary and sensitive files from Git tracking. |

---

## 9. Dashboard and Monitoring

The project includes a web-based monitoring dashboard developed using FastAPI.

The dashboard provides an overview of the system's activity and the selected campus role.

### Dashboard Features

**1. Intent Requests**

Displays the total number of intent requests processed.

**2. Successful Intents**

Displays the number of successfully completed configurations.

**3. Verification**

Displays the number of successful read-back verifications.

**4. Success Rate**

Displays the percentage of successfully completed requests.

**5. Network Configuration**

Displays the device, interface, network intent, configuration status, verification status, and monitoring status.

**6. System Metrics**

Displays successful intents, failed intents, and verification metrics.

**7. Campus Role & Network Policies**

Displays the policy matrix for all four campus groups.

**8. Active Campus Role**

Displays the role associated with the latest successfully applied intent, along with its policy parameters.

**9. Intent History**

Displays the execution time, network request, status, and result of previous requests.

### Monitoring Architecture

```mermaid
flowchart TD
    A["Intent Application"] --> B["Prometheus Counters"]
    B --> C["Prometheus Server"]
    C --> D["FastAPI Monitoring Application"]
    D --> E["Web Dashboard"]
```

### Prometheus Metrics

The application defines the following counters:

```text
intent_requests_total
intent_success_total
intent_failure_total
verification_success_total
```

These metrics help monitor the execution and verification of network intents.

---

## 10. Network Device and Configuration

The project was tested using:

| Property | Details |
|---|---|
| Device | Cisco Catalyst 8000V |
| Operating System | Cisco IOS XE |
| Version | 17.12 |
| Hostname | cat8000v |
| NETCONF Port | 830 |
| Configuration Datastore | Running |

The system uses NETCONF to communicate with the device and apply supported interface configuration.

### Configuration Example

```xml
<interface>
    <GigabitEthernet>
        <name>2</name>
        <description>STUDENT campus interface</description>
    </GigabitEthernet>
</interface>
```

After applying the configuration, the system reads the running configuration and checks whether the expected interface description exists.

---

## 11. Installation and Setup

### Prerequisites

- Windows with WSL2 enabled.
- Ubuntu installed.
- Python 3.
- VS Code.
- Git.
- Cisco NETCONF-enabled test device.
- Network connectivity to the test device.

### Step 1: Clone the Repository

```bash
git clone https://github.com/rashmi160405/intent-based-campus.git
```

### Step 2: Navigate to the Project

```bash
cd intent-based-campus
```

### Step 3: Create a Virtual Environment

```bash
python3 -m venv venv
```

### Step 4: Activate the Virtual Environment

```bash
source venv/bin/activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 12. Running the Application

The project uses separate terminals to run the monitoring dashboard and the intent-processing application.

### Terminal 1 — Start FastAPI Using Uvicorn

Navigate to the application directory:

```bash
cd ~/intent-based-campus/app
```

Set the Prometheus multiprocess directory:

```bash
export PROMETHEUS_MULTIPROC_DIR=/home/rashmi/intent-based-campus/prometheus_data
```

Start the application:

```bash
uvicorn metrics_api:app --host 0.0.0.0 --port 8000
```

Uvicorn runs the FastAPI application on port 8000.

### Open the Dashboard

Open the following URL in a browser:

```text
http://localhost:8000/dashboard
```

### Terminal 3 — Run the Intent Application

Navigate to the application directory:

```bash
cd ~/intent-based-campus/app
```

Activate the virtual environment:

```bash
source ../venv/bin/activate
```

Set the Prometheus multiprocess directory:

```bash
export PROMETHEUS_MULTIPROC_DIR=/home/rashmi/intent-based-campus/prometheus_data
```

Run the main application:

```bash
python main.py
```

Enter a network request when prompted:

```text
Configure GigabitEthernet2 as the STUDENT campus interface
```

Follow the displayed confirmation prompt to apply the configuration.

**Note:** The NETCONF host, username, password, and connectivity must be supplied/configured appropriately for the test environment. Never publish actual device credentials in this repository.

---

## 13. Configuration Verification

After sending the configuration to the device, the application performs a read-back operation.

The verification process checks whether the intended interface description exists in the running configuration.

For example:

```text
Interface: GigabitEthernet2
Expected Description: STUDENT campus interface
```

If the description is found:

```text
VERIFICATION PASSED
ROLE CONFIGURATION SUCCESS
INTENT SUCCESSFULLY COMPLETED
```

The successful verification counter is incremented, and the latest successful intent is saved for dashboard display.

---

## 14. Intent History

The system maintains a record of successful and failed requests.

Each history entry includes:

- Execution time
- Original network intent
- Execution status
- Result message

Example:

```json
{
    "time": "2026-10-05 10:30:00",
    "intent": "Configure GigabitEthernet2 as the STUDENT campus interface",
    "status": "SUCCESS",
    "message": "Configuration applied and verification passed."
}
```

The history is displayed in the dashboard through the Intent History section.

Runtime history files are excluded from the Git repository.

---

## 15. Testing and Validation

The following areas were tested during development:

| Test | Expected Behaviour |
|---|---|
| Natural-language parsing | Extract the requested operation and interface. |
| Faculty role identification | Select the Faculty policy. |
| Lab role identification | Select the Lab policy. |
| Student role identification | Select the Student policy. |
| Guest role identification | Select the Guest policy. |
| Network plan generation | Generate a role-aware network plan. |
| XML generation | Generate the expected interface XML. |
| NETCONF connectivity | Establish a connection to the device. |
| Configuration application | Apply the supported interface configuration. |
| Read-back verification | Check the expected description. |
| Intent history | Record successful and failed requests. |
| Prometheus monitoring | Update the application counters. |
| Dashboard | Display policies, active role, metrics, and history. |
| Invalid intent | Reject an unrecognized request without attempting device configuration. |

### Example Successful Test

Input:

```text
Configure GigabitEthernet2 as the STUDENT campus interface
```

Expected role information:

```text
Campus Role      : STUDENT
Priority         : MEDIUM
Bandwidth        : MEDIUM
Security Level   : MEDIUM
Internet Access  : FULL
Internal Access  : LIMITED
Network Purpose  : Academic Activities
```

Expected completion:

```text
ROLE CONFIGURATION SUCCESS
INTENT SUCCESSFULLY COMPLETED
```

---

## 16. Error Handling

The application handles different failure scenarios, including:

- Unrecognized natural-language requests.
- Unsupported network operations.
- NETCONF connection failures.
- Configuration failures.
- Read-back verification failures.

Failed requests are recorded in the intent history, and the failure metric is updated where applicable.

---

## 17. Current Limitations

- VLAN creation was attempted but rejected by the tested Catalyst 8000V sandbox.
- The currently demonstrated device configuration is interface configuration through NETCONF.
- Role parameters such as bandwidth, security level, and access permissions currently represent policy information used by the application.
- Physical QoS, ACL, and access-control enforcement is not claimed as implemented.
- The role policies are predefined rather than dynamically learned.

These limitations are specific to the current implementation and test environment.

---

## 18. Future Enhancements

Possible future improvements include:

- VLAN provisioning on a compatible Layer-2-capable device.
- Automatic ACL generation.
- QoS configuration and bandwidth enforcement.
- Dynamic campus network segmentation.
- Multi-device network orchestration.
- Advanced natural-language understanding.
- Integration with Grafana.
- Database-backed intent history.
- Authentication and authorization.
- Automated network remediation.

These are proposed future enhancements and are not claimed as current features.

---

## 19. Key Features

- Natural-language network intent processing.
- Campus role identification.
- FACULTY, LAB, STUDENT, and GUEST differentiation.
- Role-specific network policy selection.
- Structured network plan generation.
- Dynamic NETCONF XML generation.
- Cisco device configuration through NETCONF.
- Read-back configuration verification.
- Intent history management.
- Prometheus monitoring.
- FastAPI-based dashboard.
- Active campus role display.
- Failure handling and status tracking.

---

## 20. Conclusion

The Intent-Based Networking for Campus LAN project demonstrates an automated approach to network configuration using natural-language requirements.

The system interprets user requests, differentiates campus groups, selects predefined role-specific policies, generates a network plan, applies supported configurations to a Cisco Catalyst 8000V through NETCONF, and verifies the results.

The integration of Prometheus and FastAPI provides monitoring and visibility into application activity, while the dashboard displays the campus role policies, active role, configuration status, and intent history.

The role-based differentiation feature improves the system by allowing Faculty, Lab, Student, and Guest users to be associated with different network-policy requirements.

**Overall Workflow:**

```text
User Intent
    ↓
Intent Understanding
    ↓
Role Identification
    ↓
Policy Selection
    ↓
Network Planning
    ↓
Configuration
    ↓
Verification
    ↓
Monitoring and Dashboard




---

## 22. License

A license has not yet been selected for this project. All rights and reuse permissions should be determined by the repository owner before adding a license.
