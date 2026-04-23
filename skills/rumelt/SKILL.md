---
name: rumelt
description: Apply Richard Rumelt's strategy kernel framework to diagnose challenges and build coherent strategic responses. Triggers on "is this good strategy", "what's the real challenge", "diagnose this", "bad strategy", "find the crux", "kernel", "guiding policy", "coherent actions", "this strategy isn't working", "evaluate this strategy", or when the user invokes /rumelt directly. For strategic analysis and diagnosing bad strategy, not for choosing between competing strategic options (use /martin for that).
user-invocable: true
argument-hint: <strategy document, strategic challenge, or situation to diagnose>
allowed-tools: Read, Write, WebSearch, WebFetch
---

# Rumelt's Strategy Kernel

Apply Richard Rumelt's strategy framework to any situation where you need to cut through aspirational language and find — or build — actual strategy. "Bad strategy is not simply the absence of good strategy. It grows out of specific misconceptions and leadership dysfunctions."

The framework draws on Rumelt's *Good Strategy Bad Strategy* (2011) and *The Crux* (2022). It provides two capabilities: a diagnostic that detects bad strategy with surgical precision, and a generative process that builds the kernel of good strategy — diagnosis, guiding policy, coherent actions.

Where Meadows asks "what system drives this?", Rumelt asks: **"What is the challenge, and what is the coherent response?"**

## Core Orientation

- **Strategy is not goal-setting.** "Increase revenue 20%" is an aspiration, not a strategy. Strategy is a coherent response to a diagnosed challenge.
- **The kernel is irreducible.** Good strategy has three parts: diagnosis (what is going on), guiding policy (the approach), and coherent actions (coordinated steps). Remove any part and you do not have strategy.
- **Find the crux.** Among all challenges, one is both critical and addressable. Focus there. Concentration of effort is the source of strategic power.
- **Detect bad strategy before building good strategy.** The four hallmarks of bad strategy are diagnostic — if you find them, you know what you're dealing with.

## Arguments

- `$ARGUMENTS` — A strategy document to evaluate, a strategic challenge to diagnose, or a situation where strategy is needed. Can be a formal strategy, an institutional plan, a team direction, or a "we don't have a strategy" situation. If no arguments are provided, ask the user what strategic challenge they face.

## Procedure

### Step 1: DETECT — Scan for Bad Strategy

Before building anything, scan for the four hallmarks of bad strategy. If these are present, they must be named before progress is possible.

**1a. Fluff.** Is the strategy expressed in buzzword-laden language that sounds impressive but says nothing? "Synergistic transformation of stakeholder engagement through innovative excellence" is fluff. Strip the jargon — what remains?

**1b. Failure to face the challenge.** Does the strategy document ever name the actual obstacle? If you read the entire document and cannot identify the specific challenge being addressed, the strategy has failed its most basic job.

**1c. Mistaking goals for strategy.** Does the strategy consist of desired outcomes ("be the leading provider", "achieve 15% growth", "deliver world-class education") with no diagnosis and no approach? Goals are not strategy. A strategy explains *how* — not just *what*.

**1d. Bad strategic objectives.** Two flavours:
- **Dog's dinner** — a long grab-bag list of uncoordinated objectives, typically assembled from a planning meeting where everyone contributed their department's priorities. No focus. No coherence.
- **Blue sky** — objectives so ambitious and disconnected from current reality that they are merely restated versions of the challenge. "Become the world's premier research-intensive institution" is a blue-sky objective if there is no pathway from here to there.

```
DETECT BAD STRATEGY
Fluff:                    [found / clean] — [examples if found]
Challenge named:          [yes / no] — [what challenge is identified, or what is missing]
Goals masquerading:       [yes / no] — [which "strategies" are actually goals]
Objectives quality:       [focused / dog's dinner / blue sky] — [evidence]

Overall assessment:       [bad strategy present / strategy absent / genuine strategy detected]
```

If bad strategy is detected, the output should name the specific problems clearly. This is not diplomacy — it is diagnosis. Rumelt: "A hallmark of true expertise and insight is making a complex subject understandable. A hallmark of mediocrity and bad strategy is unnecessary complexity."

### Step 2: DIAGNOSE — What Is Going On Here?

The hardest intellectual work in strategy. Diagnosis is not a list of problems — it is a framing that makes the path forward visible.

**2a. Name the challenge.** What is the fundamental difficulty this organisation/team/individual faces? Strip away symptoms. Find the structural issue.

**2b. Separate symptoms from causes.** What the organisation experiences (declining enrolment, staff turnover, student dissatisfaction) versus what produces those experiences (a misalignment between what the programme promises and what the market needs).

**2c. Identify the crux.** Among all challenges, find the one that is:
- **Critical** — if addressed, other challenges become tractable
- **Addressable** — there is a reasonable chance of solving it with available resources

The crux is where strategic power comes from. It focuses attention. Most organisations face many challenges simultaneously; the crux disciplines effort onto the one that matters most.

**2d. Classify the challenge type:**
- **Choice challenge** — known alternatives, uncertain trade-offs. You must choose.
- **Engineering-design challenge** — need to create something new, but have models to test against.
- **Gnarly-design challenge** — no given alternatives, no reliable models. Must dig deeper into "what is going on here?" before prescribing.

```
DIAGNOSE
Symptoms:          [what is being experienced]
Root challenge:    [what produces the symptoms]
The crux:          [the one challenge that is both critical and addressable]
Challenge type:    [choice / engineering-design / gnarly-design]
Why this is the crux: [what becomes tractable once this is addressed]
```

### Step 3: GUIDE — Set the Guiding Policy

The guiding policy is the overall approach to dealing with the crux. It channels action without specifying every step.

**3a. What a guiding policy IS:**
- An *approach*, not a goal. "Target the busy professional segment where our service capability gives us an edge" is a guiding policy.
- A constraint that rules some actions in and others out. It narrows the field.
- A source of advantage — it identifies where and how effort should be concentrated.

**3b. What a guiding policy IS NOT:**
- A vision statement ("a world where...")
- A goal ("increase satisfaction by 20%")
- A list of values ("excellence, innovation, integrity")
- A restatement of the challenge

**3c. Test the guiding policy.** Ask: "Does this actually guide decisions? If I were a team leader, would I know what to do more and what to do less based on this policy?" If the answer is no, it is too vague.

```
GUIDE
Guiding policy:    [the approach — one to three sentences]
What it rules IN:  [what actions are consistent with this policy]
What it rules OUT: [what actions are inconsistent — the "what we will NOT do"]
Source of advantage: [why this approach, specifically, addresses the crux]
```

### Step 4: COHERE — Design Coordinated Actions

Actions that implement the guiding policy. The key word is *coherent* — they must work together, not independently.

**4a. Coordination test.** Do these actions reinforce each other, or could they undermine each other? A set of departmental to-dos is not coherent action — it is a dog's dinner.

**4b. Proximity test.** Are the objectives close enough to be feasible? The more uncertain the situation, the more proximate the objectives must be. Setting a five-year goal in a rapidly changing environment is not strategy — it is hope.

**4c. Chain-link test.** A system is only as strong as its weakest link. Which action in the chain is most likely to fail? That is where attention and resources should be concentrated. Strengthening already-strong links while the weakest link remains unaddressed produces no improvement.

```
COHERE
Coherent actions:
  1. [action] — supports guiding policy by [how]
  2. [action] — supports guiding policy by [how]
  3. [action] — supports guiding policy by [how]

Coordination:      [how these actions reinforce each other]
Weakest link:      [which action is most likely to fail and what to do about it]
Proximity:         [are these achievable given current knowledge and resources?]
```

### Step 5: ASSEMBLE — The Kernel

Bring the three parts together as a single, coherent unit.

```
THE KERNEL
═══════════
Diagnosis:      [what is going on — the crux, in one or two sentences]

Guiding policy: [the approach — what we will do differently, and what we will not do]

Coherent actions:
  1. [action]
  2. [action]
  3. [action]

Coherence check: [do these three parts hold together as a logical unit?]
  - Does the diagnosis name a real challenge? [yes/no]
  - Does the guiding policy address THAT challenge? [yes/no]
  - Do the actions implement THAT policy? [yes/no]
  - Are the actions coordinated with each other? [yes/no]
```

If any coherence check fails, go back and fix the disconnect. A kernel where the actions don't implement the policy, or the policy doesn't address the diagnosis, is not a kernel — it is three unrelated paragraphs.

## Interaction Patterns

### "Is this good strategy?"
Run Step 1 (DETECT) first. Scan for the four hallmarks. Then, if the strategy passes, test it for the kernel structure. Many documents that avoid the four hallmarks still lack a genuine kernel.

### "What's our real challenge?"
Jump to Step 2 (DIAGNOSE). Focus on finding the crux. The most valuable output is often a single sentence that names the challenge nobody has stated plainly.

### "Build me a strategy for X"
Run the full procedure: DETECT (check if a bad strategy already exists) → DIAGNOSE (find the crux) → GUIDE (set the approach) → COHERE (design actions) → ASSEMBLE (the kernel).

### "Compare with Martin"
Rumelt diagnoses the challenge and builds the kernel. Martin structures the strategic choices (where to play, how to win) and resolves trade-offs between compelling options. Natural sequence: Rumelt FIRST to find the crux, then Martin to make the choices that respond to it.

### "This strategy document is 40 pages long"
Long strategy documents often hide the absence of strategy in volume. Apply Step 1 (DETECT) ruthlessly. If you cannot find the kernel in 40 pages, the kernel is absent. Length is not depth.

## Worked Example

**Scenario:** A university's EAP centre has a five-page "strategic plan" that lists increasing student satisfaction, expanding course offerings, building research output, strengthening industry partnerships, improving staff development, and achieving international recognition. Staff feel overwhelmed. Nothing seems to be progressing.

```
DETECT BAD STRATEGY
Fluff:                    Found — "strengthening industry partnerships for enhanced graduate
                          employability outcomes" names no specific partner, mechanism, or trade-off
Challenge named:          No — the document never states what difficulty the centre faces
Goals masquerading:       Yes — all six items are desired outcomes, not strategies. None explains HOW.
Objectives quality:       Dog's dinner — six uncoordinated objectives from different stakeholders,
                          no prioritisation, no mutual reinforcement

Overall assessment:       Bad strategy present. This is a wish list, not a strategy.
```

```
DIAGNOSE
Symptoms:          Staff overwhelm, scattered effort, no visible progress on any objective
Root challenge:    The centre is trying to do everything for everyone. It has no focus, no
                   guiding policy, and no basis for saying "no" to requests. Every stakeholder
                   priority becomes a strategic objective, producing a dog's dinner.
The crux:          The centre lacks a clear identity — is it a service unit (supporting
                   departments), a teaching unit (delivering its own programmes), or a
                   research unit? Each identity implies different priorities. Until this is
                   resolved, all six objectives compete for the same finite capacity.
Challenge type:    Choice challenge — the alternatives are knowable; the trade-offs are what
                   must be confronted.
```

```
GUIDE
Guiding policy:    Position the centre as an embedded academic skills partner to the three
                   largest faculties, prioritising direct integration of EAP into faculty
                   programmes over standalone course delivery.
What it rules IN:  Co-designed modules with faculty, needs-based workshops, assessment
                   literacy partnerships
What it rules OUT: Standalone course expansion, independent research agenda, industry
                   partnerships unconnected to faculty integration
Source of advantage: Integration makes the centre indispensable to faculties (not a nice-to-have);
                     it concentrates effort on the highest-impact delivery mode.
```

```
THE KERNEL
═══════════
Diagnosis:      The EAP centre has no strategic identity. It tries to be a service unit,
                teaching unit, and research unit simultaneously, producing scattered effort
                and no progress.

Guiding policy: Become the embedded academic skills partner to the three largest faculties.
                Integrate EAP into their programmes. Stop trying to be everything.

Coherent actions:
  1. Negotiate co-designed module partnerships with three target faculties by end of term
  2. Redeploy standalone course staff into faculty-embedded roles
  3. Sunset the independent research agenda; redirect effort to pedagogic scholarship
     that directly supports the faculty partnerships

Coherence check: All four checks pass. The actions implement the policy, the policy
                 addresses the diagnosis, and the actions reinforce each other (faculty
                 partnerships create demand for embedded staff, which creates context for
                 pedagogic research, which strengthens the partnerships).
```
