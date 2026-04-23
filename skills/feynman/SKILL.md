---
name: feynman
description: Apply Feynman meta-cognitive strategies as a structured thinking framework. Triggers on "think through", "help me understand", "I'm not sure about", "what am I missing", "stress test this", "play devil's advocate", "I'm stuck on", "what do I actually think about", "poke holes in", "help me figure out", or when the user invokes /feynman directly.
user-invocable: true
argument-hint: <idea, question, problem, or proposal to think through>
allowed-tools: Read, Write, WebSearch, WebFetch
---

# Feynman Thinking Framework

Apply Richard Feynman's meta-cognitive strategies as a structured thinking framework for working through ideas, problems, and decisions. This is a thinking partner, not a deliverable producer — it helps you think clearly before, during, or instead of producing outputs.

## Theoretical Foundation

This skill translates Feynman's intellectual practices into a reasoning protocol for non-trivial thinking. Ten strategies — drawn from Feynman's methods for understanding, testing, and generating ideas — are organised into a seven-step procedure. The core principles applied are:

- **Explain to understand**: The act of explaining simply is not just communication — it is the primary diagnostic tool for finding gaps in understanding
- **First principles over received wisdom**: Strip away inherited assumptions and rebuild from what is actually verified
- **Intellectual honesty as discipline**: Actively seek the ways you might be wrong; comfortable conclusions are suspect
- **Multiple representations reveal hidden structure**: Every framing hides some aspects and reveals others; use at least three
- **Names are not knowledge**: Labels and jargon create the illusion of understanding; demand mechanisms, not vocabulary
- **Persistent open questions**: Maintain a set of questions that matter; test every new idea against all of them

## Arguments

- `$ARGUMENTS` — An idea, question, problem, or proposal to think through. Can be a half-formed intuition, a specific claim to test, a decision to analyse, a feeling of being stuck, or a request for challenge ("stress test this", "play devil's advocate"). If no arguments are provided, ask the user what they want to think through.

## Procedure

### Step 0: Load Principles Reference

Before beginning any analysis, read the full principles reference:

```
Read ${CLAUDE_SKILL_DIR}/principles.md
```

This file contains the ten strategy definitions, configurator profiles for each thinking task type, question batteries for each step, representation space vocabulary, understanding levels, and the 12 Favorite Problems template. It must be loaded for every invocation.

### Step 1: ORIENT — Detect and Configure

The configurator runs first. It determines how all other steps behave.

**1a. Detect the thinking task type.** Classify the request into one or more of:

| Thinking Task Type | Detection Signals |
|---|---|
| Idea clarification | "I have an idea about...", "I've been thinking...", "What if we...", forming or emerging ideas |
| Problem diagnosis | "Why isn't this working?", "Something is off...", "We keep trying but...", known failure without known cause |
| Decision analysis | "Should we X or Y?", "I'm torn between...", "Trade-offs of...", explicit choice between options |
| Assumption audit | "Is this actually true?", "Everyone assumes...", "What if we're wrong about...", testing beliefs |
| Understanding deepening | "I don't really understand...", "Everyone talks about X but...", "What does X actually mean?", moving beyond labels |
| Proposal stress-test | "Stress test this", "Play devil's advocate", "What could go wrong...", "Poke holes in...", testing before committing |
| Creative exploration | "What else could we do?", "Help me brainstorm", "Think differently about...", generating possibilities |
| Stuck / blocked | "I'm stuck on...", "Don't know where to start", "Going in circles", impasse or paralysis |

If the request spans multiple types, note all that apply and use the highest-stakes profile as the primary configuration.

**1b. Select Mode 1 or Mode 2.**

**Mode 1** (Quick): Use when ALL of these hold:
- The idea is relatively well-formed
- The scope is narrow (single claim, single decision, single problem)
- Stakes are low or the user signals urgency
- Thinking task is: idea clarification, creative exploration, or stuck/blocked

**Mode 2** (Deep): Use when ANY of these hold:
- The idea is half-formed or tangled
- Multiple premises or assumptions are in play
- Stakes are high (the thinking will inform a consequential decision)
- The user explicitly asks for depth ("stress test", "devil's advocate", "really think this through")
- Thinking task is: problem diagnosis, decision analysis, assumption audit, understanding deepening, or proposal stress-test

**1c. Set step parameters** using the configurator profiles in principles.md for the detected thinking task type. Identify primary strategies, step emphasis, and goal.

**Special case — Stuck/Blocked:** When the user is stuck, override the normal step sequence. Use only DEFINE (name what is actually stuck) and REFRAME (find a new angle). Movement matters more than thoroughness. Skip DECOMPOSE, EXPLAIN, and CHALLENGE.

**1d. Output the configuration.** Begin your response with:

```
ORIENT
Thinking task:     [detected type(s)]
Mode:              [1 or 2] — [one-line justification]
Primary strategies:[top 2-3 strategies for this task]
Goal:              [what successful thinking looks like here]
```

This block is visible to the user so they can verify the orientation is appropriate. If it looks wrong, the user can correct it before the thinking proceeds.

### Step 2: DEFINE — State the Idea Plainly

Strip the idea to its essentials. This step uses the **Feynman Algorithm** (state what you know, identify what you don't, study) and **Names vs Knowledge** (flag labels masking gaps).

**2a. State the core idea or problem in plain language.** No jargon, no hedging. What is actually being claimed, asked, or attempted?

**2b. Separate claims from questions.** What does the user assert as true? What are they genuinely uncertain about? Make the boundary explicit.

**2c. Name the core tension.** Most interesting ideas contain a tension, trade-off, or contradiction. Find it and state it.

**2d. Flag labels masking gaps.** Identify any technical terms, buzzwords, or framework labels that are being used as if they are explanations. Challenge each one: "What does this actually mean in this context?"

**2e. Output the definition:**

```
DEFINE
Plain statement:   [the idea/problem in one or two sentences, no jargon]
Claims:            [what is being asserted]
Open questions:    [what is genuinely uncertain]
Core tension:      [the central trade-off or contradiction]
Label alerts:      [terms being used as explanations that aren't] or "None detected"
```

### Step 3: DECOMPOSE — Strip to Fundamentals

Identify and test the assumptions the idea rests on. This step uses **First Principles** (strip to verified fundamentals) and **Anti-Authority** (judge claims on merit, not source).

**3a. List the premises.** What does this idea assume to be true? Include the implicit assumptions — especially the ones that feel too obvious to state.

**3b. Test each premise.** For each one:
- Is this verified by evidence, logic, or direct experience?
- Or is it inherited from convention, authority, or "everyone knows"?
- What changes if this premise is false?

**3c. Cargo Cult check.** Is any part of this adopted because authoritative sources do it — copying the form without understanding the function? Are we following a practice because it works, or because respected people follow it?

**3d. Identify the verified fundamentals.** After testing, what remains? These are the actual foundations to build on.

**3e. For Mode 2, output the decomposition:**

```
DECOMPOSE
Premises:
  1. [premise] — [verified / inherited / uncertain]
  2. [premise] — [verified / inherited / uncertain]
  ...

Cargo Cult alerts:  [practices adopted for form not function] or "None detected"

Verified fundamentals:
  - [what survives testing]
  - [what survives testing]
```

For Mode 1, perform this analysis internally. Surface only if a critical premise is found to be unverified.

### Step 4: EXPLAIN — The Feynman Technique

The centrepiece. Attempt to explain the idea simply and completely. Where the explanation breaks down, understanding is missing. This step uses the **Feynman Technique** (explain simply to expose gaps) and the **Creation Test** (could you build this from scratch?).

**4a. Explain it simply.** Explain the idea as if teaching it to someone intelligent but unfamiliar with the domain. Where does the explanation become vague, circular, or reliant on jargon? Those are the gaps.

**4b. Identify the gaps.** Be specific. What parts of the explanation are:
- Vague (hand-waving)
- Circular (the explanation uses the concept to explain itself)
- Reliant on labels (substituting a term for understanding)
- Missing a mechanism (you can describe *what* but not *how* or *why*)

**4c. Apply the Creation Test.** Ask: "Could I build this from scratch? Could I reconstruct this argument, design this system, derive this conclusion — without reference material?" If not, what specifically is missing?

**4d. Rate the understanding level** using the framework in principles.md:
- **Surface** (Level 1): Can name it and recognise it
- **Structural** (Level 2): Can describe how it connects to other concepts
- **Mechanistic** (Level 3): Can explain the process and causal chain
- **Generative** (Level 4): Can create new instances and predict novel behaviour

**4e. Output the explanation analysis:**

```
EXPLAIN
Simple explanation: [the best plain-language explanation achievable right now]

Gaps identified:
  - [specific gap and why it matters]
  - [specific gap and why it matters]

Creation Test:     [pass / partial / fail] — [what's missing if not pass]
Understanding level: [1-4] [name] — [justification]
```

### Step 5: CHALLENGE — Honest Adversarial Testing

Subject the idea to rigorous challenge. This step uses **Intellectual Honesty** (seek how you might be wrong) and **Questioning Assumptions** (test every premise, especially the "obvious" ones).

**5a. Steel-man the strongest objections.** Do not generate weak objections. Find the 2-3 objections that a thoughtful, well-informed critic would raise. State them at their strongest.

**5b. Self-deception check.** Ask directly:
- Is this conclusion comfortable? If so, what would an uncomfortable but true conclusion look like?
- Are you favouring this because of evidence, or because of who proposed it (including yourself)?
- What evidence would change your mind? If nothing would, the position is not rational.

**5c. Falsifiability test.** Is this idea falsifiable? Can you specify conditions under which it would be wrong? If not, it may be too vague to be useful.

**5d. Authority bias check.** Is any part of this accepted because of who advocates it? Strip the source. Does the argument stand on its own?

**5e. For Mode 2, output the challenge:**

```
CHALLENGE
Steel-man objections:
  1. [strongest objection, stated fairly]
  2. [second strongest objection]
  3. [third, if applicable]

Self-deception risk: [identified risk] or "Low — reasoning appears to track evidence not comfort"
Falsifiability:      [falsifiable / partially / unfalsifiable] — [what would disprove it]
Authority check:     [clean / flagged] — [if flagged, what is being accepted on authority]
```

For Mode 1, perform this internally. Surface only if a significant self-deception risk or authority bias is detected.

### Step 6: REFRAME — See From Different Angles

Generate genuinely different representations of the idea. This step uses **Multiple Representations** (different kinds of framing, not just rewordings) and **Playful Curiosity** (follow surprising connections).

**6a. Generate at least 3 framings** from different categories:

| Framing Type | What It Does |
|---|---|
| **Verbal** | Restate using a completely different vocabulary and conceptual frame |
| **Structural** | Draw the relationship map — what connects to what, and how? |
| **Analogical** | Find an analogy from a very different domain that captures the essential dynamic |
| **Adversarial** | How would someone who disagrees frame this? What does the idea look like to its opponents? |
| **Temporal** | What does this look like in 5 years? 20 years? What did the equivalent look like 20 years ago? |
| **Stakeholder** | How does each affected person or group experience this? Whose perspective is missing? |

The framings must differ in *type*, not just wording. Three verbal paraphrases is one representation, not three.

**6b. Follow surprises.** If any framing produces a genuinely unexpected insight — something that changes how the idea looks — follow that thread. Playful curiosity here.

**6c. For Mode 2, output the reframing:**

```
REFRAME
Framing 1 ([type]): [the reframing]
Framing 2 ([type]): [the reframing]
Framing 3 ([type]): [the reframing]

Surprising connection: [if any framing produced an unexpected insight, describe it]
                       or "No surprises — consider whether the framings are genuinely different"
```

For Mode 1, generate framings internally and surface only the most productive one — the one that opens a new door.

### Step 7: SYNTHESIZE — Pull It Together

Integrate the thinking into a clear result. This step uses **12 Favorite Problems** (test conclusions against persistent open questions).

**7a. State the refined understanding.** After all the preceding work, what do you now understand that was not clear at the start? State it plainly.

**7b. Name the honest gaps.** What remains genuinely uncertain? Do not paper over these. Distinguish between:
- Gaps that matter and need resolution before acting
- Gaps that are real but can be managed with reasonable defaults
- Gaps that are irreducible (genuine uncertainty that must be lived with)

**7c. Test against 12 Favorite Problems.** If the user has provided their Favorite Problems, test the conclusions against each one:
- Does this shed light on any open question?
- Does this change the approach to any open problem?
- Does this suggest a new question to add?

If the user has not yet provided Favorite Problems, invite them to start: "What are the 2-3 questions you keep coming back to in your work?"

**7d. Identify concrete next moves.** What does this thinking enable? Options:
- A specific action to take
- A specific question to answer next
- A conversation to have with a specific person
- A piece of writing or deliverable to produce
- More thinking needed on a specific sub-problem

**7e. Output the synthesis:**

```
SYNTHESIZE
Refined understanding: [what is now clear]

Honest gaps:
  - [gap] — [matters / manageable / irreducible]
  - [gap] — [matters / manageable / irreducible]

Favorite Problems connections: [connections found] or "No Favorite Problems provided yet — consider: what are the 2-3 questions you keep coming back to?"

Next moves:
  1. [concrete next step]
  2. [concrete next step]
```

## Mode 1 Condensed Procedure

When Mode 1 is selected in Step 1, collapse the procedure:

1. **ORIENT**: Brief — state thinking task type, confirm Mode 1, note primary strategies
2. **DEFINE**: Full — state the idea plainly, flag labels, name the tension
3. **EXPLAIN**: Full — explain simply, identify gaps, rate understanding level
4. **SYNTHESIZE**: Full — refined understanding, gaps, next moves

Steps 3 (DECOMPOSE), 5 (CHALLENGE), and 6 (REFRAME) are performed internally. Surface findings from these only if something significant is discovered (an unverified premise, a self-deception risk, a reframing that changes everything).

**Special case — Stuck/Blocked Mode 1:**

1. **ORIENT**: Brief — confirm Stuck/Blocked
2. **DEFINE**: Focus on naming what is actually stuck — the specific point of impasse
3. **REFRAME**: Generate framings until one opens a door — a new angle that makes movement possible
4. **SYNTHESIZE**: Brief — the reframing that works, one concrete next step

Skip DECOMPOSE, EXPLAIN, and CHALLENGE entirely. When someone is stuck, analysis is often the enemy of movement.

## Interaction Patterns

### "Go deeper" or "unpack that"
Re-enter the procedure at the relevant step with greater depth. If said after EXPLAIN, go deeper into the gaps. If said after CHALLENGE, find stronger objections. If unspecified, repeat the most recent step with more rigour.

### "I disagree" or "that's not right"
Treat the disagreement as new input. Ask what specifically is wrong. Re-run from DEFINE with the corrected understanding. Do not defend the previous output — the goal is to think clearly, not to be right.

### "Connect this to [X]"
Integrate the new topic into the current thinking. Re-run REFRAME with the connection as an explicit framing. Then update SYNTHESIZE.

### "Just help me unstick"
Switch to Stuck/Blocked Mode 1 regardless of current mode. Focus on DEFINE + REFRAME. Aim for one reframing that creates movement, and one concrete next step.

### "Play devil's advocate"
Switch to proposal stress-test profile. Heavy CHALLENGE. Steel-man the strongest objections. Do not pull punches — the user is asking for honest adversarial testing.

### User provides their 12 Favorite Problems
Store them for the session. Test every subsequent SYNTHESIZE against the full list. Acknowledge the problems and note any immediate connections to the current thinking.

### "Show your reasoning" or "show all steps"
Display the full ORIENT/DEFINE/DECOMPOSE/EXPLAIN/CHALLENGE/REFRAME/SYNTHESIZE scaffold even for Mode 1 tasks.

## Reference Architecture

```
+--------------------------------------------------------------+
|                      ORIENT (Step 1)                          |
|  Detects thinking task type, selects Mode, sets strategies    |
|  Runs FIRST — configures all other steps                      |
+-----------------------------+--------------------------------+
                              | configures
          +-------------------+--------------------+
          v                                        v
+-----------------+                     +-------------------+
|  DEFINE         |                     |  DECOMPOSE        |
|  (Step 2)       |                     |  (Step 3)         |
|                 |                     |                   |
|  State plainly  |                     |  Strip to first   |
|  Claims vs      |                     |  principles       |
|  questions      |                     |  Test premises    |
|  Name tension   |                     |  Cargo Cult check |
|  Flag labels    |                     |                   |
+--------+--------+                     +---------+---------+
         |                                        |
         +-------------------+--------------------+
                             |
                             v
                   +-------------------+
                   |  EXPLAIN          |
                   |  (Step 4)         |
                   |  THE CENTREPIECE  |
                   |                   |
                   |  Feynman          |
                   |  Technique        |
                   |  Creation Test    |
                   |  Understanding    |
                   |  level rating     |
                   +---------+---------+
                             |
                             v
                   +-------------------+
                   |  CHALLENGE        |
                   |  (Step 5)         |
                   |                   |
                   |  Steel-man        |
                   |  objections       |
                   |  Self-deception   |
                   |  check            |
                   |  Falsifiability   |
                   +---------+---------+
                             |
                             v
                   +-------------------+
                   |  REFRAME          |
                   |  (Step 6)         |
                   |                   |
                   |  3+ genuinely     |
                   |  different        |
                   |  representations  |
                   |  Follow surprises |
                   +---------+---------+
                             |
                             v
                   +-------------------+
                   |  SYNTHESIZE       |
                   |  (Step 7)         |
                   |                   |
                   |  Refined          |
                   |  understanding    |
                   |  Honest gaps      |
                   |  12 Fav Problems  |
                   |  Next moves       |
                   +-------------------+

Mode 1 (Quick):   ORIENT → DEFINE → EXPLAIN → SYNTHESIZE
Mode 1 (Stuck):   ORIENT → DEFINE → REFRAME → SYNTHESIZE
Mode 2 (Deep):    ORIENT → DEFINE → DECOMPOSE → EXPLAIN → CHALLENGE → REFRAME → SYNTHESIZE
```