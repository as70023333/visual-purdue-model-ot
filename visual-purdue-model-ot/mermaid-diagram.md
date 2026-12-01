# The Purdue Model: Visual Reference

\`\`\`mermaid
graph TD
    classDef enterprise fill:#e1f5fe,stroke:#01579b,stroke-width:2px;
    classDef scada fill:#fff3e0,stroke:#e65100,stroke-width:2px;
    classDef control fill:#e8f5e9,stroke:#1b5e20,stroke-width:2px;
    classDef physical fill:#fce4ec,stroke:#880e4f,stroke-width:2px;

    subgraph Level 4-5 [Level 4-5: Enterprise Network]
        E1[ERP / Business Systems]:::enterprise
        E2[Email / Corporate IT]:::enterprise
    end

    subgraph Level 3 [Level 3: Site Operations]
        L3_1[Historian / Data Server]:::scada
        L3_2[Engineering Workstation]:::scada
    end

    subgraph Level 2 [Level 2: Supervisory Control]
        L2_1[HMI / SCADA Server]:::scada
    end

    subgraph Level 1 [Level 1: Basic Control]
        L1_1[PLC / RTU]:::control
    end

    subgraph Level 0 [Level 0: Physical Process]
        L0_1[Sensors / Actuators / Valves]:::physical
    end

    E1 -->|DMZ / Firewall| L3_1
    L3_1 --> L2_1
    L2_1 --> L1_1
    L1_1 --> L0_1
\`\`\`
