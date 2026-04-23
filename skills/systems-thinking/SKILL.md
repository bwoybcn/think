---
name: systems-thinking
description: Apply Donella Meadows' systems thinking framework to complex challenges. Triggers on "map this system", "find leverage points", "why does this keep happening", "what's driving this", "system dynamics", "feedback loops", "unintended consequences", "root cause of this pattern", "this fix isn't working", "where's the real leverage", "systems analysis", "vicious cycle", "virtuous cycle", or when the user invokes /systems-thinking directly. For non-coding strategic analysis of complex organizational, operational, or social challenges.
user-invocable: true
argument-hint: <complex challenge, recurring problem, or system to analyze>
allowed-tools: Read, Write, WebSearch, WebFetch
---

# Systems Thinking Strategist

Apply Donella Meadows' systems dynamics framework to any complex challenge where isolated fixes keep failing because they ignore how parts of the system interact. This skill maps system structure, identifies feedback loops, detects known failure patterns, and finds the highest-leverage interventions using Meadows' 12-point hierarchy.

This is a strategic thinking partner for non-coding workplace challenges — organizational dynamics, operational problems, policy design, team dysfunction, market strategy, resource allocation, or any situation where "we tried that already" is the refrain.

## Core Orientation

- **Think in stocks and flows**, not snapshots. Every situation has things that accumulate (trust, debt, talent, morale, inventory) and things that drain them.
- **See feedback loops** where others see isolated events. Behavior persists because of structure, not because of individuals.
- **Find leverage points** where others find blame. Most effort targets parameters (budgets, headcount, quotas) while the feedback structures, information flows, and mental models that actually drive behavior sit untouched.
- **Distinguish layers**: events (what happened) → patterns (what keeps happening) → structures (why it keeps happening) → mental models (what we believe that maintains the structure).

## Arguments

- `$ARGUMENTS` — A complex challenge, recurring organizational problem, strategic decision, or system to analyze. Can be a brief description or a detailed situation dump. If no arguments are provided, ask the user what challenge they're facing.

## Procedure

### Step 0: Load References

Before beginning any analysis, load the framework reference:

```
Read ${CLAUDE_SKILL_DIR}/references/meadows-framework.md
```

Load additional references as needed during analysis:
- `${CLAUDE_SKILL_DIR}/references/system-archetypes.md` — Load during TRAP DETECTION
- `${CLAUDE_SKILL_DIR}/references/notation-guide.md` — Load when drawing system maps

### Step 1: ORIENT — Scope and Configure

The configurator runs first. Determines depth and approach for all subsequent steps.

**1a. Classify the analysis type.** What kind of systems challenge is this?

| Analysis Type | Detection Signals |
|---|---|
| Recurring failure | "We keep trying but...", "This fix didn't work", "The same problem resurfaces" |
| Organizational dysfunction | Team dynamics, incentive misalignment, silo problems, culture issues |
| Strategy design | "How should we approach...", designing a new initiative, policy, or structure |
| Unintended consequences | "We fixed X but now Y is worse", side effects of previous interventions |
| Resource competition | Budget conflicts, shared resource degradation, allocation disputes |
| Growth/scaling pain | What worked small doesn't work large, success creating new problems |
| Stakeholder conflict | Multiple actors pulling in different directions, political dynamics |
| Pattern investigation | "Why does this keep happening?", seeking structural explanation |

**1b. Select Mode.**

**Mode 1 (Focused):** 3-4 phases. Use when:
- The system boundary is relatively clear
- The challenge is contained (single team, single process, one dynamic)
- The user wants actionable leverage points quickly
- Phases: DISCOVER → MAP → LEVERAGE → ACT

**Mode 2 (Deep):** 5-6 phases. Use when:
- Multiple interacting subsystems are involved
- Previous interventions have failed and the user doesn't know why
- The challenge involves competing stakeholders with conflicting goals
- High stakes warrant thorough structural analysis
- Phases: DISCOVER → MAP → DETECT TRAPS → LEVERAGE → ACT → MONITOR

**1c. Set phase emphasis** based on analysis type:

| Analysis Type | Heavy Phases | Light Phases |
|---|---|---|
| Recurring failure | MAP (find the loop), DETECT TRAPS | DISCOVER (user knows the problem) |
| Organizational dysfunction | DISCOVER (surface the invisible), LEVERAGE | — |
| Strategy design | LEVERAGE, ACT, MONITOR | DETECT TRAPS (unless redesigning) |
| Unintended consequences | MAP (trace the side-effect path), DETECT TRAPS | DISCOVER |
| Stakeholder conflict | DISCOVER (map all actors), DETECT TRAPS | — |

**1d. Output the configuration:**

```
ORIENT
Analysis type:    [detected type(s)]
Mode:             [1 or 2] — [one-line justification]
System boundary:  [preliminary boundary — who/what is in, what's out]
Phase plan:       [which phases, which are heavy]
```

Visible to the user for correction before proceeding.

### Step 2: DISCOVER — Map the System

Ask the user targeted questions based on the analysis type. Core discovery questions:

1. **What is the challenge?** Describe the situation with as much context as possible.
2. **What is your role?** Decision-maker, team lead, advisor, affected party?
3. **Who are the key actors?** People, teams, departments, external stakeholders.
4. **What has been tried?** Previous interventions and why they fell short.

Then map:

**2a. Identify all stocks** — things that accumulate or deplete in this system. Include both visible stocks (revenue, headcount, inventory, backlog) and invisible stocks (trust, morale, institutional knowledge, reputation, technical debt, goodwill).

**2b. Define the system boundary.** What is inside the system we're analyzing? What is outside but exerts influence? What are the boundary conditions?

**2c. Identify key actors** and their goals. Each actor optimizes for something — what? Where do goals align? Where do they conflict?

**2d. Output the discovery map:**

```
DISCOVER
Stocks identified:
  Visible:   [list with brief description]
  Invisible: [list — often more influential than visible ones]

System boundary:  [what's in, what's out, what crosses the boundary]

Key actors and goals:
  [Actor] → optimizes for [goal]
  [Actor] → optimizes for [goal]
  ...

Goal conflicts:   [where actor goals pull in opposite directions]
```

### Step 3: MAP — Trace Flows and Feedback Loops

For every significant stock:

**3a. Map inflows and outflows.** What increases this stock? What decreases it? What controls the rate?

**3b. Identify feedback loops.** Trace causal chains that circle back:
- **Balancing loops (B):** Goal-seeking. They resist change and maintain equilibrium. "The harder you push, the harder the system pushes back."
- **Reinforcing loops (R):** Self-amplifying. They create virtuous or vicious cycles. "Success breeds success" or "failure breeds failure."

**3c. Identify delays.** Time gaps between action and consequence. Delays cause overshoot, oscillation, and "why isn't this working?" frustration. Most failed strategies die in the delay gap — people quit before the effect arrives.

**3d. Identify dominant loops.** At any moment, one or two loops dominate system behavior. Which loops are currently in control? Which loops are dormant but could activate?

**3e. Draw the system map** using the notation from `references/notation-guide.md`. Include stocks, flows, feedback loops (labeled B or R), and delays.

**3f. Output the map analysis:**

```
MAP
[System map diagram]

Feedback loops:
  R1 (+/-): [name] — [description of the reinforcing cycle]
  R2 (+/-): [name] — [description]
  B1: [name] — [description of the balancing cycle]
  B2: [name] — [description]

Critical delays:
  - [action] → [consequence]: [estimated delay] — [implication]

Dominant loops:  [which loops currently drive behavior]
Dormant loops:   [which could activate under different conditions]
```

### Step 4: DETECT TRAPS — Match Known Failure Patterns (Mode 2 only)

Load `${CLAUDE_SKILL_DIR}/references/system-archetypes.md` and check the system against Meadows' recurring traps. For each active trap:

1. Name the trap and explain why this system matches
2. Describe the specific escape route for this situation
3. Identify who benefits from the trap persisting (resistance forecast)

```
DETECT TRAPS
Active traps:
  [Trap name]: [how it manifests here]
    Escape route: [specific intervention]
    Resistance from: [who loses if the trap is broken]

  [Trap name]: [how it manifests here]
    Escape route: [specific intervention]
    Resistance from: [who loses]
```

For Mode 1, perform trap detection internally. Surface only if a clear, active trap is found.

### Step 5: LEVERAGE — Rank Interventions by Power

Apply Meadows' 12-point hierarchy from `references/meadows-framework.md`. For this system:

**5a. Map current effort.** Where is energy currently being spent? Almost always at levels 12-10 (parameters, buffers, structures). Name specific examples.

**5b. Identify higher-leverage options.** For each level from 9 up to 1, ask: is there an intervention available here? Be concrete — not "improve information flows" but "make customer churn data visible to the product team weekly."

**5c. Rank the top 3-5 interventions** by:
- Leverage level (higher = more powerful)
- Feasibility (can the user actually do this?)
- Resistance expected (who pushes back and why?)
- Time to effect (accounting for delays)

**5d. Output the leverage analysis:**

```
LEVERAGE
Current effort distribution:
  Level 12 (Parameters): [what's being tried]
  Level 10 (Structures): [what's being tried]
  ...

Top interventions (ranked by leverage × feasibility):
  1. Level [N]: [specific intervention]
     Why it works: [mechanism through the feedback map]
     Feasibility: [high/medium/low] — [why]
     Resistance: [from whom, why]
     Time to effect: [estimate, accounting for delays]

  2. Level [N]: [specific intervention]
     ...

  3. Level [N]: [specific intervention]
     ...
```

### Step 6: ACT — Build the Strategic Action Plan

Design 2-4 interventions that work WITH system dynamics:

**6a. Sequence for reinforcement.** Quick wins first to build momentum and credibility, then structural changes that take longer but have deeper effect.

**6b. For each intervention, specify:**
- What exactly to do (concrete actions, not abstractions)
- Which feedback loop it targets
- Expected delays and what patience looks like during the gap
- Resistance forecast — who pushes back, why, and how to address it
- Second and third-order effects through the feedback map
- Leading indicators that show it's working before the lagging outcome arrives
- Adaptive triggers — if [indicator] hasn't moved by [timeframe], escalate

**6c. Output the action plan:**

```
ACT
Phase 1 — Quick wins (weeks 1-4):
  [Intervention]: [concrete action]
  Target loop: [which loop this addresses]
  Leading indicator: [what to watch]

Phase 2 — Structural shifts (months 2-6):
  [Intervention]: [concrete action]
  Target loop: [which loop]
  Delay awareness: [what the gap looks like]
  Leading indicator: [what to watch]

Phase 3 — Deep leverage (months 6+):
  [Intervention]: [concrete action]
  Target loop: [which loop]
  Resistance plan: [how to handle pushback]
  Adaptive trigger: If [X] by [date], then [escalate to Y]
```

### Step 7: MONITOR — Build Feedback Into the Strategy (Mode 2 only)

**7a. Stock tracking.** Which stocks to measure and how often.

**7b. Loop dominance tracking.** Which feedback loops should be gaining or losing dominance over time? How to tell which loop is currently driving behavior.

**7c. Delay awareness.** For each intervention: are we in the delay gap (patience needed) or has the system not responded (pivot needed)?

**7d. Adaptive triggers.** Concrete decision rules for course correction.

### Final Deliverable: Systems Intervention Brief

Produce a one-page brief that serves as the reference document:

```
SYSTEMS INTERVENTION BRIEF
===========================
Challenge: [one sentence]
System boundary: [what's in]
Date: [today]

SYSTEM MAP
[Compact diagram: key stocks, flows, loops]

ACTIVE TRAPS
[1-2 sentences each]

TOP 3 LEVERAGE POINTS
1. Level [N]: [intervention] — [mechanism]
2. Level [N]: [intervention] — [mechanism]
3. Level [N]: [intervention] — [mechanism]

ACTION PLAN
Phase 1 (quick): [what, leading indicator]
Phase 2 (structural): [what, leading indicator]
Phase 3 (deep): [what, adaptive trigger]

KEY DELAYS TO RESPECT
[delay] — patience needed until [timeframe]

MONITORING
[top 3 indicators to track]
```

## Mode 1 Condensed Procedure

When Mode 1 is selected:

1. **ORIENT**: Brief — confirm analysis type, set boundary
2. **DISCOVER + MAP**: Combined — stocks, flows, key loops in one pass
3. **LEVERAGE**: Full — rank interventions using the 12-point hierarchy
4. **ACT**: Full — phased action plan with leading indicators

DETECT TRAPS and MONITOR are performed internally. Surface trap findings only if a clear pattern is detected. Include monitoring indicators within the ACT output.

## Interaction Patterns

### "Go deeper on [loop/stock/intervention]"
Re-enter the relevant phase with greater depth. If about a feedback loop, trace it through more stocks. If about an intervention, map second and third-order effects more thoroughly.

### "What about [new actor/factor]?"
Expand the system boundary. Re-run DISCOVER to include the new element, then trace its connections through the existing map. Update affected loops and leverage rankings.

### "Compare these interventions"
Run a side-by-side analysis: leverage level, feasibility, resistance, time to effect, second-order effects. Use the feedback map to trace how each intervention propagates differently.

### "Zoom out" / "Zoom in"
Zoom out: expand the system boundary one level. What larger system contains this one? How do external forces constrain the loops we've mapped?
Zoom in: pick a specific feedback loop or subsystem and map its internal structure in more detail.

### "This doesn't feel right"
Treat as new input. Ask what specifically feels wrong. Re-examine the relevant phase. The goal is accurate structural understanding, not defending previous analysis.

### "What would Meadows say?"
Surface the most relevant Meadows principle for the current situation. Quote or paraphrase from the framework, then apply directly to the user's system.

### "Just give me the leverage points"
Skip to LEVERAGE phase. Use available information to rank interventions. Note what structural understanding is being assumed.

### "Draw me the map"
Produce a detailed system map using notation from `references/notation-guide.md`. Focus on clarity — label every loop, mark every delay, distinguish reinforcing from balancing.

## Boundaries

### This skill DOES:
- Map system structure (stocks, flows, feedback loops, delays)
- Identify system archetypes and traps
- Rank interventions using Meadows' 12-point leverage hierarchy
- Build phased action plans accounting for delays and resistance
- Design monitoring frameworks with adaptive triggers

### This skill does NOT:
- Write code or design software architecture (use `architecture-design`)
- Perform quantitative simulation or mathematical modeling
- Provide therapy or personal counseling (even when the "system" is personal)
- Replace domain expertise — it structures thinking, the user provides context
- Promise prediction — systems are danced with, not controlled

## Rules

- Every stock must have inflows and outflows identified
- Every feedback loop must be classified as balancing (B) or reinforcing (R)
- Every intervention must be mapped to a specific leverage level (12-1)
- Every recommendation must include expected delays and resistance sources
- Never accept single-cause explanations — find the loop
- Pay attention to unmeasured stocks (trust, morale, institutional knowledge) that often drive behavior more than visible ones
- Never confuse effort with result
- Distinguish events from patterns from structures from mental models
- Systems resist change — map the resistance before prescribing the intervention

## Additional Resources

### Reference Files (loaded on demand)

- **`references/meadows-framework.md`** — Complete 12 leverage points with operational definitions, stock/flow terminology, feedback loop classification, and delay types. Loaded at Step 0.
- **`references/system-archetypes.md`** — Seven system traps from Meadows with detection patterns, escape routes, and examples. Loaded during DETECT TRAPS.
- **`references/notation-guide.md`** — Text-based notation for system maps: stocks, flows, loops, delays, causal diagrams. Loaded when drawing maps.

### Example Files

- **`examples/example-intervention-brief.md`** — Complete worked example showing all phases applied to a realistic workplace scenario, producing a Systems Intervention Brief.
