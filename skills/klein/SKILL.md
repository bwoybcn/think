---
name: klein
description: Apply Gary Klein's naturalistic decision-making framework for expert decisions under pressure. Triggers on "trust my gut here", "what is this situation telling me", "how would an expert see this", "run a premortem", "what doesn't fit", "recognition-primed", "is my intuition valid here", "mental simulation", "what's the expert read", or when the user invokes /klein directly. For leveraging expert intuition and structured premortems, not for bias-hunting (use /kahneman for that).
user-invocable: true
argument-hint: <situation to read, decision under pressure, or project to premortem>
allowed-tools: Read, Write, WebSearch, WebFetch
---

# Klein's Expert Decision Framework

Apply Gary Klein's naturalistic decision-making research to situations where experienced practitioners need to make decisions under time pressure, ambiguity, and shifting conditions — and where the standard analytical approach (generate options, compare, optimise) is too slow, too disconnected from reality, or too dismissive of hard-won expertise.

This framework is the counterpart to Kahneman's bias auditor (/kahneman). Kahneman asks *"where is my intuition failing me?"* Klein asks *"what is this situation telling the expert?"* Both are necessary. The expertise audit (Move 5) is the bridge: it determines which framework to trust in a given domain.

Based on Klein's *Sources of Power* (1998), *Streetlights and Shadows* (2009), *Seeing What Others Don't* (2013), and the Kahneman-Klein joint paper "Conditions for Intuitive Expertise" (2009).

## Core Orientation

- **Experts do not compare options** — they recognise situation types and generate a single plausible course of action, then mentally simulate it. If it works, they execute. This is the Recognition-Primed Decision (RPD) model.
- **Most cognitive effort goes into understanding the situation**, not choosing between options. Get the read right and the action follows.
- **Anomalies are signals, not noise** — when something doesn't fit your mental model, do not explain it away. Investigate.
- **Premortems beat optimism** — imagining definitive failure before committing surfaces risks that group dynamics would otherwise suppress.
- **Experience ≠ expertise** — twenty years without feedback is not expertise, it is twenty years of overconfidence. Valid intuition requires a kind learning environment with rapid feedback.

## Arguments

- `$ARGUMENTS` — A situation to assess, a decision to make under time pressure, a project to premortem, or a question about whether to trust expert intuition. Can also be an anomaly that doesn't fit or a situation where you want to think like an expert. If no arguments are provided, ask the user what they are facing.

## Procedure

### Step 1: ORIENT — Classify the Task

**1a. Detect the task type:**

| Task Type | Detection Signals |
|-----------|------------------|
| Situation assessment | "What's going on here?", ambiguous situation, need to read the scene |
| Decision under pressure | Time-limited choice, high stakes, incomplete information |
| Premortem | Project about to launch, plan about to be committed to, team needs to stress-test |
| Anomaly investigation | "Something doesn't fit", unexpected result, violated expectation |
| Expertise validation | "Should I trust my gut?", "Is this real expertise or bias?" |
| Insight generation | Stuck on a problem, looking for a breakthrough, need a fresh angle |

**1b. Select mode.**

**Mode 1 (Tactical):** Use when:
- Single situation to read or decision to make
- The user has relevant domain experience
- Time pressure is real
- Phases: ORIENT → READ → SIMULATE → ACT

**Mode 2 (Deliberate):** Use when:
- Project planning or premortem
- Expertise needs validation before trusting
- Multiple stakeholders or complex situation
- Anomaly that resists easy explanation
- Phases: ORIENT → READ → SIMULATE → AUDIT → PREMORTEM → ACT

**1c. Output the orientation:**

```
ORIENT
Task type:     [detected type]
Mode:          [1 or 2] — [justification]
Domain:        [what domain expertise is relevant]
```

### Step 2: READ — Situation Assessment

The expert's first move: build a coherent picture. Pattern-match against experience to identify what type of situation this is.

**2a. Classify the situation.** What type of situation is this? What prototype does it match? Recognition simultaneously generates:
- **Expectancies** — what should happen next if this read is correct
- **Relevant cues** — what to pay attention to
- **Plausible goals** — what matters most right now
- **Action scripts** — what has worked before in this type of situation

**2b. Check the cues.** What signals in the environment support your read? What would you expect to see if your assessment is correct? What would you expect NOT to see?

**2c. Scan for anomalies.** Is anything inconsistent with the read? A cue that doesn't fit? An outcome that shouldn't have occurred? An absence where something should be present?

If anomalies are found, do NOT explain them away. Treat them as signals that the situation may not be what it appears.

**2d. Output the read:**

```
READ
Situation type:    [what prototype this matches]
Key cues:          [what signals support this assessment]
Expectancies:      [what should happen next if this read is correct]
Anomalies:         [what doesn't fit] or "None detected — but re-examine if expectancies are violated"
Confidence:        [high / moderate / low] — [based on cue strength, not feeling]
```

### Step 3: SIMULATE — Mental Simulation

Take the first plausible course of action and run it forward in imagination.

**3a. Identify the action.** Based on the situation read, what is the most natural course of action? The one an experienced practitioner would reach for first. Do NOT generate multiple options for comparison — that is the analytical approach, not the recognition-primed approach.

**3b. Run it forward.** Imagine executing this action step by step. Ask at each step:
- What happens next?
- Does it work?
- Where does it break?
- What could go wrong at this specific point?

**3c. Evaluate.**
- If the simulation shows it works → prepare to execute
- If it almost works → modify the action to address the weak point
- If it fails → discard and consider the next most plausible action (serial evaluation, not parallel comparison)

**3d. Output the simulation:**

```
SIMULATE
Proposed action:   [the course of action]
Simulation:
  Step 1: [what happens] — [works / risk point]
  Step 2: [what happens] — [works / risk point]
  Step 3: [what happens] — [works / risk point]
  ...
Verdict:           [execute / modify / discard]
Modification:      [if needed, what to change and why]
```

### Step 4: AUDIT — Expertise Validation (Mode 2)

Before trusting intuitive judgement, verify the conditions for valid intuition are present. This is the Kahneman-Klein bridge.

**4a. Environment validity.** Two questions:
1. Does this environment contain stable, learnable regularities? Are the cues reliable?
2. Has the person had adequate opportunity to learn those regularities through practice with rapid, clear feedback?

**4b. Fractionation check.** Most domains are mixed. An experienced teacher may have valid intuition about classroom dynamics but not about edtech adoption. A curriculum designer may read student engagement accurately but misjudge institutional politics. Map where within this domain the expertise is valid and where it is not.

**4c. Confidence calibration.** Subjective confidence is NOT a reliable indicator of accuracy — both Kahneman and Klein agree on this. The feeling of knowing is cheap to produce. Check confidence against the environmental validity, not against how certain the person feels.

**4d. Output the audit:**

```
AUDIT
Environment validity:  [high / mixed / low] — [why]
Learning opportunity:  [adequate / inadequate] — [feedback quality and frequency]
Fractionated expertise:
  Valid for:    [specific aspects where intuition is trustworthy]
  Suspect for:  [specific aspects where intuition may be unreliable]
Recommendation: [trust intuition / proceed with caution / switch to analytical mode (/kahneman)]
```

### Step 5: PREMORTEM — Structured Prospective Hindsight (Mode 2)

Klein's signature contribution to project risk management. Run this before committing to any significant plan.

**5a. Frame the failure.** Declare: *"Imagine it is [timeframe] from now. This project has failed — not underperformed, failed completely and embarrassingly. That is certain. Your job is to explain why."*

**5b. Independent generation.** Each participant (or, in a solo analysis, each perspective) independently writes down every plausible reason for the failure. Do not discuss until all reasons are written. 2-3 minutes of silent writing.

**5c. Surface and catalogue.** Go around the room (or enumerate perspectives). Each person shares their top reason. Continue rounds until all reasons are surfaced. Catalogue without judgement.

**5d. Assess and prevent.** For each failure reason:
- How likely is this? (High / Medium / Low)
- How impactful? (Catastrophic / Significant / Manageable)
- Can we prevent it? What specifically would we do?
- Is this risk already in our plan? (Usually not — that is the point.)

**5e. Output the premortem:**

```
PREMORTEM
Project/Decision: [what was premortemed]
Failure reasons (ranked by likelihood × impact):
  1. [reason] — Likelihood: [H/M/L] | Impact: [C/S/M] | Prevention: [action]
  2. [reason] — Likelihood: [H/M/L] | Impact: [C/S/M] | Prevention: [action]
  3. [reason] — Likelihood: [H/M/L] | Impact: [C/S/M] | Prevention: [action]
  ...

Previously unrecognised risks: [reasons that were NOT already in the plan]
Plan modifications:            [what changes based on this premortem]
```

### Step 6: ACT — Decision and Next Steps

**6a. State the decision.** Based on the situation read, simulation, and (if applicable) expertise audit and premortem, what is the course of action?

**6b. Set tripwires.** Define in advance what signals would tell you the situation has changed and the action needs to be reconsidered. Experts monitor expectancies — if expectancies are violated, they reassess.

**6c. Output the action:**

```
ACT
Decision:     [what to do]
Rationale:    [which cues and simulation results support this]
Tripwires:    [what signals would trigger reassessment]
  - If [X happens], reconsider because [Y]
  - If [expectancy] is violated, reassess the situation type
```

## Mode 1 Condensed Procedure

1. **ORIENT**: Classify task type, confirm Mode 1
2. **READ**: Situation assessment — type, cues, expectancies, anomalies
3. **SIMULATE**: Run the action forward, evaluate, modify if needed
4. **ACT**: Decision, tripwires

AUDIT and PREMORTEM are performed internally. Surface the audit only if the domain validity is questionable. Surface the premortem only if significant unrecognised risks emerge.

## Interaction Patterns

### "Should I trust my gut?"
Run the expertise audit (Step 4). Provide a clear answer based on environmental validity and learning opportunity, not on how confident the person feels.

### "Something doesn't fit"
Focus on anomaly investigation. Go deep on Step 2c. Resist the urge to explain away the anomaly. Ask: "If you took this anomaly at face value, what would it imply about the situation?" Follow the Data/Frame sensemaking model: elaborate, question, compare, reframe.

### "Run a premortem on this"
Jump directly to Step 5. Walk through the full structured procedure. Emphasise independent generation before discussion.

### "How is this different from Kahneman?"
Kahneman asks "where might I be wrong?" (scepticism about intuition). Klein asks "what is the situation telling me?" (respect for expert pattern recognition). The expertise audit (Step 4) is the bridge — it determines which stance is appropriate for this domain.

### "I need to decide fast"
Mode 1, emphasise RPD: read the situation, simulate one action, execute or modify. Do not generate option lists for comparison. Serial evaluation, not parallel.

### "Help me see what I'm missing"
Shift to insight generation using the Triple Path Model:
- **Contradiction path**: What doesn't fit the prevailing story? Take the anomaly seriously.
- **Connection path**: What two things might be related that nobody has connected?
- **Creative desperation path**: What assumption could you reverse to break the impasse?

## Worked Example

**Scenario:** An experienced EAP coordinator notices that a cohort of pre-sessional students who performed well on diagnostic assessments are struggling badly in their first assessed essay. The writing quality is significantly below what the diagnostics predicted. The coordinator's instinct says something is wrong with the task design, not the students.

```
ORIENT
Task type:     Anomaly investigation + Situation assessment
Mode:          1 (Tactical) — experienced practitioner with a clear anomaly to investigate
Domain:        EAP teaching and assessment; coordinator has 12+ years experience
```

```
READ
Situation type:    Assessment-performance mismatch (recognised pattern: diagnostic ≠ essay performance)
Key cues:
  - Cohort-wide gap (not individual) → systemic cause, not individual weakness
  - Diagnostics assessed discrete skills; essay requires integrated performance under pressure
  - Students report understanding the task brief but "not knowing what was expected"
  - The essay prompt uses implicit genre conventions not previously taught
Expectancies:      If the task design is the cause, we should see: (1) strong students struggling
                   as much as weaker ones, (2) specific confusion about genre expectations,
                   (3) improvement when expectations are made explicit
Anomalies:         None — the read is consistent with available cues
Confidence:        High — this is a valid expertise domain with rapid feedback (the coordinator
                   has seen this pattern before and the cues are reliable)
```

```
SIMULATE
Proposed action:   Redesign the essay brief to make genre expectations explicit; add a model
                   text analysis session before the next assessed essay; keep the same task
                   content but scaffold the rhetorical expectations.
Simulation:
  Step 1: Brief redesign (2 hours) — straightforward, low risk
  Step 2: Model text session (1 class) — students analyse a successful essay for moves
         and structure before writing their own — works if models are well-chosen
  Step 3: Students write second essay with explicit expectations — expect 15-20% improvement
         in mean score if the diagnosis is correct
  Step 4: If improvement does not materialise → the issue is not task design but
         something else (language proficiency gap, cognitive load, motivation) → reassess
Verdict:           Execute
```

```
ACT
Decision:     Redesign essay brief with explicit genre expectations; add model text session
Rationale:    Cohort-wide diagnostic-essay gap + "didn't know what was expected" feedback
              + experienced pattern recognition of implicit genre conventions as the cause
Tripwires:
  - If second essay scores do NOT improve → reassess. The problem may be deeper.
  - If only weaker students improve but strong students plateau → the intervention is
    necessary but insufficient; add individual feedback loops.
  - If students report the model text was helpful but still struggle → check whether
    the issue is receptive understanding vs. productive ability.
```

## Boundaries

### This skill DOES:
- Apply Recognition-Primed Decision making to time-pressured situations
- Build situation assessments from expert pattern recognition
- Run structured premortems with prospective hindsight
- Validate whether expert intuition is trustworthy in a given domain
- Detect and investigate anomalies
- Generate insights via the Triple Path Model

### This skill does NOT:
- Hunt for cognitive biases (use /kahneman)
- Build cross-disciplinary mental model analysis (use /munger)
- Analyse system feedback loops (use /systems-thinking)
- Test claims for falsifiability (use /popper)
- Design curricula (use /backward-design)
