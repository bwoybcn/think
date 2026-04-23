# System Map Notation Guide

Text-based notation for drawing system maps in monospace environments. Loaded when constructing system diagrams.

---

## Core Elements

### Stocks

Stocks are drawn as boxes. They represent things that accumulate or deplete.

```
[Stock Name]
```

For stocks with current state information:

```
[Trust: LOW]          [Headcount: 45]          [Backlog: GROWING]
```

### Flows

Flows are arrows showing what fills or drains stocks. Use `──→` for flows and label them.

```
Inflow                                      Outflow
───────→ [Stock] ───────→
hiring      │     attrition
            │
```

Or vertically:

```
         hiring
           │
           ▼
      [Headcount]
           │
           ▼
        attrition
```

### Flow Rate Controls

When something controls a flow rate, connect it with a dashed line or annotation:

```
               hiring
                 │
  budget ──┐    ▼
           └→ [Headcount]
                 │
                 ▼
              attrition ←── workload
```

---

## Feedback Loops

### Reinforcing Loops (R)

Self-amplifying cycles. Label with `R` and a number. Add `+` or `-` to indicate virtuous or vicious.

```
        ┌──────────────────────────────┐
        │                              │
        ▼                              │
  [Team Skill] ──→ Project Success ──→ Reputation ──→ Talent Attraction
                                                            │
        R1 (+) Virtuous talent cycle ◄──────────────────────┘
```

Compact notation for reinforcing loops:

```
R1 (+) Virtuous talent cycle:
  Team Skill → Project Success → Reputation → Talent Attraction → Team Skill
```

```
R2 (-) Burnout death spiral:
  Understaffing → Overwork → Burnout → Attrition → Understaffing
```

### Balancing Loops (B)

Goal-seeking cycles. Label with `B` and a number.

```
        ┌──────────────────────────────┐
        │                              │
        ▼                              │
  [Headcount] ──→ Gap from Target ──→ Hiring Pressure
        ▲                                    │
        │                                    │
        └────────── Recruiting ◄─────────────┘

  B1: Hiring equilibrium
```

Compact notation:

```
B1 Hiring equilibrium:
  Headcount below target → Hiring pressure ↑ → Recruiting → Headcount ↑ → Gap closes → Hiring pressure ↓
```

### Delay Markers

Mark delays with `~~` or `[DELAY]` on the arrow:

```
Training ──~~──→ [Skill Level]
                  (6-month delay)
```

```
Investment ──[DELAY: 12mo]──→ [Revenue Growth]
```

---

## Causal Link Notation

### Positive Links (+)

More of A leads to more of B (or less of A leads to less of B). Same direction.

```
A ──(+)──→ B
```

### Negative Links (-)

More of A leads to less of B (or less of A leads to more of B). Opposite direction.

```
A ──(-)──→ B
```

### Full Causal Diagram

```
Workload ──(+)──→ Stress ──(+)──→ Errors
    ▲                                 │
    │              (+)                │
    └─────────── Rework ◄────────────┘

    R(-) Error-rework spiral
```

---

## Complete System Map Template

### Small Map (3-5 stocks, 2-3 loops)

```
SYSTEM MAP: [Title]
═══════════════════

                    hiring                    attrition
                      │                          ▲
                      ▼                          │
budget ──┐      [Headcount] ──────────────→ workload ──→ burnout
         │           │                                      │
         │           ▼                                      │
         └→ [Capacity] ──→ [Output Quality]                 │
                 │              │                            │
                 │              ▼                            │
                 │         [Reputation]                      │
                 │              │                            │
                 └──────────────┘                            │
                                                            │
                 ◄──────────────────────────────────────────┘

LOOPS:
  R1 (-) Burnout spiral: Low headcount → High workload → Burnout → Attrition → Lower headcount
  R2 (+) Quality flywheel: Capacity → Output quality → Reputation → Hiring → Headcount → Capacity
  B1     Budget constraint: Spending → Budget depletes → Hiring slows → Headcount stabilizes

DELAYS:
  Hiring → Productive capacity: 3-6 months (onboarding)
  Quality improvement → Reputation change: 6-12 months
```

### Large Map (6+ stocks, 4+ loops)

For complex maps, use a layered approach:

```
SYSTEM MAP: [Title]
═══════════════════

LAYER 1 — Core Operations
─────────────────────────
[Stock A] ──→ [Stock B] ──→ [Stock C]
    ▲              │              │
    │              ▼              ▼
    └──── [Stock D] ◄──── [Stock E]

LAYER 2 — Human Dynamics
─────────────────────────
[Morale] ──→ [Effort] ──→ [Quality]
    ▲                          │
    └──────────────────────────┘

CROSS-LAYER CONNECTIONS
───────────────────────
[Stock C] ──(-)──→ [Morale]     (operational pressure erodes morale)
[Quality] ──(+)──→ [Stock A]    (quality drives inflows to core stock)
```

---

## Intervention Overlay

When showing proposed interventions on an existing map, mark them with `★`:

```
[Headcount] ──→ workload ──→ burnout
                    │
            ★ Cap workload ratio    ← Intervention: Level 5 (Rule change)
            ★ Weekly burnout pulse  ← Intervention: Level 6 (Information flow)
```

---

## Quick Reference Summary

| Element | Notation | Example |
|---------|----------|---------|
| Stock | `[Name]` | `[Trust]` |
| Flow | `──→` with label | `hiring ──→` |
| Positive causal link | `──(+)──→` | `Quality ──(+)──→ Reputation` |
| Negative causal link | `──(-)──→` | `Workload ──(-)──→ Morale` |
| Reinforcing loop | `R#` | `R1 (+) Growth flywheel` |
| Balancing loop | `B#` | `B1 Budget constraint` |
| Delay | `~~` or `[DELAY]` | `──~~──→ (6mo)` |
| Intervention | `★` | `★ New dashboard (Level 6)` |
| Loop direction | `(+)` virtuous, `(-)` vicious | `R2 (-) Burnout spiral` |
