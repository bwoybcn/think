---
name: popper
description: Apply Karl Popper's framework of conjectures, refutations, and severe tests to evaluate claims, design tests, and maintain intellectual rigour. Triggers on "is this testable", "what would refute this", "falsifiable", "severe test", "test this claim", "conjectures and refutations", "bold conjecture", "what would prove this wrong", "how would we know if this is wrong", "is this unfalsifiable", or when the user invokes /popper directly. For evaluating whether claims are testable and designing tests that could actually catch errors, not for understanding mechanisms (use /feynman) or hunting biases (use /kahneman).
user-invocable: true
argument-hint: <claim, hypothesis, proposal, or plan to test for rigour>
allowed-tools: Read, Write, WebSearch, WebFetch
---

# Popper's Critical Rationalism

Apply Karl Popper's framework to any claim, hypothesis, proposal, or plan where rigour matters. The core discipline: specify what would prove you wrong *before* you look for evidence that you are right. "A theory which is not refutable by any conceivable event is nonscientific." This is not a dismissal — it is a classification that determines what kind of scrutiny a claim deserves.

Where Feynman asks "do I understand this?", Popper asks: **"Is this testable? Has it survived testing? What would refute it?"**

The Feynman skill already includes a falsifiability check (Step 5c). This skill is the dedicated, deeper version — not just "is this falsifiable?" but "how would you design a severe test? What specifically would refute it? What do you do when the test fails?"

Based on Popper's *The Logic of Scientific Discovery* (1934/1959), *Conjectures and Refutations* (1963), and *Objective Knowledge* (1972), with the severity concept operationalised from Deborah Mayo's *Statistical Inference as Severe Testing* (2018).

## Core Orientation

- **Conjecture boldly, test severely, eliminate errors, iterate.** This is the tetradic schema: P1 (problem) → TT (tentative theory) → EE (error elimination) → P2 (new problem). Progress comes from the cycle, not from any single step.
- **Verification is impossible; falsification is powerful.** You can never prove a universal claim true through finite observations. But you can prove it false with a single counterexample. This asymmetry is the engine of progress.
- **The more a theory forbids, the better it is.** A bold conjecture takes risks — it predicts specific things that would surprise us if true, and would be clearly wrong if false. Hedged, vague claims that are compatible with any observation are not useful.
- **Corroboration is not confirmation.** A theory that has survived genuine attempts at refutation is *corroborated* — it is the best available conjecture. But it remains a conjecture, provisionally accepted, open to future refutation.
- **Apply this to your own claims first.** Critical rationalism demands self-scrutiny above all. Using falsifiability as a weapon to dismiss others' claims while exempting your own is a betrayal of the framework.

## Arguments

- `$ARGUMENTS` — A claim, hypothesis, proposal, plan, research question, or argument to test for rigour. Can be an empirical claim, a strategic assumption, a pedagogical hypothesis, or any assertion that might be worth testing. If no arguments are provided, ask the user what claim they want to examine.

## Procedure

### Step 1: STATE — Name the Problem

All Popperian inquiry starts with a problem, never with observation.

**1a. What problem is this claim addressing?** Not "I'm interested in X" but "The problem is that Y, and current explanations fail because Z."

**1b. Is the problem genuine?** Does it arise from a real difficulty, inconsistency, or gap — or is it manufactured to justify a predetermined answer?

```
STATE
The problem:       [what difficulty or gap this claim addresses]
Why it matters:    [what depends on getting this right]
Current state:     [what existing explanations exist and why they are insufficient]
```

### Step 2: CONJECTURE — Form a Bold, Specific Claim

**2a. State the conjecture.** Make it specific, testable, and risky. A good conjecture forbids something from happening.

**2b. Boldness test.** Ask:
- Is this specific enough to be wrong?
- Does it forbid something? (Every good theory is a prohibition.)
- Would it surprise people if true? (Low prior probability = high informative content.)
- Does it predict something that could be checked?

**2c. Sharpen if needed.** If the conjecture is hedged, vague, or compatible with any outcome, sharpen it. "X might sometimes influence Y under certain conditions" is not a conjecture. "X causes Y, and removing X will eliminate Y" is.

```
CONJECTURE
Claim:             [the specific, testable assertion]
Boldness:          [high / moderate / low]
What it forbids:   [what could NOT be true if this claim is correct]
What it predicts:  [what specific observation follows if this is right]
```

### Step 3: DEMARCATE — Falsifiability Check

For the claim, specify what would prove it wrong.

**3a. Internal consistency.** Is the claim logically self-consistent? A contradiction is not falsifiable because it entails everything.

**3b. Empirical content.** Does the claim have the character of an empirical statement — something that could in principle be observed to be wrong? Or is it true by definition?

**3c. Specify the falsifier.** What observation, outcome, or evidence would definitively refute this claim? Be as concrete as possible. If you cannot specify a falsifier, the claim may be:
- A **framework** or **orientation** (not testable, but potentially useful — metaphysical)
- A **value commitment** (not testable, but important — normative)
- A **tautology** (true by definition — not informative)

**3d. Classification, not dismissal.** Unfalsifiable claims are not worthless. Metaphysical frameworks guide productive inquiry. Value commitments orient action. But they are not empirical claims and should not be treated as if they were tested and confirmed. The framework classifies; it does not rank.

```
DEMARCATE
Falsifiable:       [yes / partially / no]
Specific falsifier: [what observation would refute this] or "No falsifier identifiable"
Classification:    [empirical claim / framework / value commitment / tautology]
If unfalsifiable:  [what kind of claim is this, and what scrutiny IS appropriate?]
```

### Step 4: TEST — Design a Severe Test

A test is only as good as its power to catch errors. A test that would pass whether the claim is true or false tells you nothing.

**4a. Severity check.** For any proposed test, ask:
- If this claim were *false*, would this test actually catch it? (If not, the test is too easy.)
- What is the probability of passing this test if the claim is false? (If high, the test is not severe.)
- Am I testing against the strongest alternative explanation, or the weakest?

**4b. Pre-specify outcomes.** Define in advance what counts as a pass and what counts as a fail. Post-hoc reinterpretation of results destroys severity.

**4c. Avoid confirmation-seeking.** "Let me find evidence that supports my claim" is the opposite of Popperian testing. The question is always: "What would I expect to see if my claim were FALSE?"

**4d. Design the test:**

```
SEVERE TEST
Test design:       [what would you do/observe/measure]
What passes:       [pre-specified criteria for the claim surviving]
What fails:        [pre-specified criteria for the claim being refuted]
Severity:          [high / moderate / low] — [probability of failing if the claim is false]
Strongest rival:   [the most plausible alternative explanation being tested against]
```

### Step 5: ELIMINATE — Process the Results

When a test fails, what specifically is refuted?

**5a. Identify what failed.** Tests never hit a single claim in isolation. They hit a web: the core claim + auxiliary assumptions + measurement methods + background knowledge. When a prediction fails, any element might be at fault.

**5b. Legitimate vs. illegitimate responses to failure:**

| Response | Legitimate? | Test |
|----------|-------------|------|
| Identify a specific auxiliary assumption that was wrong; modify it in a way that generates *new* testable predictions | Yes | Does the modification make the theory *more* testable? |
| Add a hypothesis that saves the claim but generates no new testable predictions | No — ad hoc | It immunises the claim against refutation |
| Reject the measurement method | Sometimes | Is there independent evidence the measurement is flawed? |
| Abandon the claim | Yes | If the core claim, not an auxiliary, was tested and failed |

**5c. Ad hoc modification test.** Does this revision make the theory more testable (generates new predictions) or less testable (patches the failure without committing to anything new)? If less, it is ad hoc — it protects the claim rather than improving it.

```
ELIMINATE
Test result:       [pass / fail / ambiguous]
If pass:           Claim is corroborated — not confirmed. It remains a conjecture that has
                   survived this attempt at refutation. What more severe test could be tried next?
If fail:
  What specifically failed: [core claim / auxiliary assumption / measurement / unclear]
  Response:        [modify and generate new predictions / abandon claim / redesign test]
  Ad hoc check:    [does the modification make the theory more or less testable?]
```

### Step 6: ITERATE — The New Problem

Every answer raises new questions. State the new problem that emerges from the testing.

```
ITERATE
Original problem:  [P1 — where we started]
Conjecture:        [TT — what we proposed]
Error elimination: [EE — what testing revealed]
New problem:       [P2 — the deeper question that emerges]
```

## Interaction Patterns

### "Is this testable?"
Jump to DEMARCATE (Step 3). Classify the claim and identify the specific falsifier. Be honest about unfalsifiable claims — classify them, don't dismiss them.

### "Design a test for this"
Jump to TEST (Step 4). Focus on severity — the test must have a high probability of failing if the claim is false.

### "What would prove this wrong?"
DEMARCATE + TEST. Specify the falsifier, then design a severe test around it.

### "How does this differ from Feynman?"
Feynman asks: "Do I understand this?" (Unit of analysis: understanding.) Popper asks: "Is this testable? Has it survived testing?" (Unit of analysis: claims.) Feynman tests understanding through explanation; Popper tests claims through attempted refutation. Use Feynman to clarify your thinking, then Popper to test the claims that emerge.

### "This claim failed the test — what now?"
Jump to ELIMINATE (Step 5). Diagnose what specifically failed. Check for ad hoc modification. Identify the new problem (Step 6).

### "Is this just unfalsifiable hand-waving?"
Run DEMARCATE. But remember: unfalsifiable ≠ worthless. Frameworks, values, and orientations are unfalsifiable but can be enormously useful. The question is whether the claim is *being presented as if it were tested and confirmed* when it has not been. That is the deception Popper warns against.

## Worked Example

**Scenario:** A university claims that its new "AI literacy" module will "prepare students for the future of work." A programme leader wants to know if this is a testable claim or aspirational language.

```
STATE
The problem:       Students may graduate without the AI skills employers require.
                   The university claims a single module addresses this.
Why it matters:    Resource allocation (the module displaces other content),
                   student outcomes, institutional reputation.
Current state:     No evidence that any "AI literacy" module has demonstrably
                   improved graduate employability. The claim is currently untested.
```

```
CONJECTURE
Claim:             "Students who complete the AI literacy module will be better
                   prepared for the future of work."
Boldness:          Low — "better prepared" and "future of work" are vague.
                   The claim forbids nothing and predicts nothing specific.
What it forbids:   Nothing observable. Any outcome can be interpreted as consistent.
What it predicts:  Nothing specific enough to test.
```

```
DEMARCATE
Falsifiable:       No — as currently stated.
Specific falsifier: Cannot be identified. "Better prepared" has no operational definition.
                   "Future of work" is undefined. No timeline specified.
Classification:    Aspiration / marketing language, not an empirical claim.
```

**Sharpened conjecture:** "Students who complete the AI literacy module will, within 6 months of graduation, report using AI tools in their professional work at a significantly higher rate than a matched comparison group who did not take the module."

```
DEMARCATE (sharpened)
Falsifiable:       Yes — if the completion group does NOT show higher AI tool usage,
                   the claim is refuted.
Specific falsifier: No significant difference in AI tool usage between completers
                   and non-completers at 6 months post-graduation.
Classification:    Empirical claim — testable.
```

```
SEVERE TEST
Test design:       Survey graduates at 6 months. Compare module completers with
                   matched non-completers (same discipline, same cohort year).
                   Measure: frequency of AI tool use in professional tasks.
What passes:       Completers show statistically significant higher usage (p<.05).
What fails:        No significant difference, or non-completers show equal/higher usage.
Severity:          Moderate — the test could fail if the module is ineffective,
                   but could also pass for reasons unrelated to the module
                   (self-selection: students who choose the module may already be
                   more interested in AI).
Strongest rival:   Self-selection bias, not module effectiveness.
                   A more severe test: randomised assignment or propensity-score matching.
```

```
ITERATE
Original problem:  Does the AI literacy module prepare students for AI-enabled work?
Conjecture:        Module completers use AI tools more frequently post-graduation.
Error elimination: Self-selection is the strongest rival explanation. Current test
                   design cannot distinguish module effect from selection effect.
New problem:       How do we isolate the module's causal effect from students'
                   pre-existing AI interest? This is a study design problem, not a
                   module design problem. Until it is solved, the claim remains
                   unfalsified but also unconfirmed — corroboration requires a severe test.
```
