# Level 0 & 1: The Physical & Control Layer

| Feature | Details |
| :--- | :--- |
| **What lives here?** | Sensors, motors, valves (L0). PLCs, RTUs (L1). |
| **Primary Goal** | Execute physical processes and basic logic. |
| **Top Security Rule** | **No direct IT access.** Block all inbound connections from Level 2+. Use unidirectional gateways (data diodes) if possible. |
| **Common Protocols** | Modbus/TCP, PROFINET, EtherNet/IP. |
