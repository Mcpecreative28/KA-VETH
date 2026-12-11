# Knowledge Architecture Diagrams

## Skill selection and verification

```mermaid
flowchart TD
    U[User request] --> P[Parse goal and constraints]
    P --> M[Master skill]
    M --> D[Select primary domain]
    D --> W[Load one domain playbook]
    W --> S[Select minimum specialist set]
    S --> E[Review required source material]
    E --> V[Define verification criteria]
    V --> O[Return method, evidence needs and limitations]
```

## Context lifecycle

```mermaid
flowchart LR
    A[Stable instructions] --> C[Focused context]
    B[Task-specific input] --> C
    D[Selected specialists] --> C
    E[Relevant evidence] --> C
    C --> F[AI assistant]
    F --> G[Result and evidence summary]
    G --> H{More work needed?}
    H -->|Yes| C
    H -->|No| I[Final deliverable]
```

## Evaluation loop

```mermaid
flowchart TD
    A[Freeze baseline] --> B[Measure quality and token cost]
    B --> C[Change one method]
    C --> D[Repeat same benchmark]
    D --> E{Quality preserved?}
    E -->|No| F[Reject change]
    E -->|Yes| G{Useful improvement?}
    G -->|No| F
    G -->|Yes| H[Record evidence and adopt]
```

These diagrams describe knowledge workflows. This repository does not include an execution runtime, agent loop, provider client, terminal controller, or automatic tool backend.
