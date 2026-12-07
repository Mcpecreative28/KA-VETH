# Architecture Diagrams

## Runtime routing

```mermaid
flowchart TD
    U[User request] --> P[Parse goal and constraints]
    P --> M[Master orchestrator]
    M --> D[Select primary domain]
    D --> W[Load one domain playbook]
    W --> S[Select minimal specialist set]
    S --> E[Retrieve only needed evidence and examples]
    E --> X[Execute bounded workflow]
    X --> V[Verify against acceptance criteria]
    V -->|Pass| O[Deliver result and evidence]
    V -->|Gap found| R[Retrieve missing context or revise]
    R --> X
    V -->|Blocked| B[Report blocker and uncertainty]
```

## Context and token lifecycle

```mermaid
flowchart LR
    A[Stable instructions] --> C[Context builder]
    B[Task-specific input] --> C
    D[Retrieved specialists] --> C
    E[Relevant evidence] --> C
    C --> F[Model call]
    F --> G[Compact task state]
    G --> H{More work needed?}
    H -->|Yes| I[Append next step]
    I --> C
    H -->|No| J[Final output]
```

## Token optimization loop

```mermaid
flowchart TD
    A[Freeze baseline] --> B[Measure tokens and quality]
    B --> C[Apply one optimization]
    C --> D[Repeat same benchmark]
    D --> E{Quality within threshold?}
    E -->|No| F[Reject optimization]
    E -->|Yes| G{Token or cost improvement?}
    G -->|No| F
    G -->|Yes| H[Record evidence and adopt]
```

These diagrams describe the intended workflow. They do not imply that a runtime, cache, or measurement backend is included in this instruction repository.
