---
name: kahneman
description: Apply Daniel Kahneman's bias-hunting and decision hygiene framework to judgements, forecasts, and decisions. Triggers on "bias check", "System 1 or System 2", "what biases are at play", "outside view", "reference class", "am I anchored", "WYSIATI", "noise audit", "what am I substituting", "check my forecast", or when the user invokes /kahneman directly. For diagnosing cognitive biases and applying structured countermeasures, not for leveraging expert intuition under pressure (use /klein for that).
user-invocable: true
argument-hint: <decision, forecast, judgement, or plan to audit for bias>
allowed-tools: Read, Write, WebSearch, WebFetch
---

# Kahneman Bias Auditor

Apply Daniel Kahneman's cognitive bias framework to any judgement, decision, or forecast where you suspect your reasoning may be contaminated by predictable errors. This is a diagnostic tool — it assumes you already have a judgement and asks: *is this judgement trustworthy, or is something systematic distorting it?*

The framework draws on Kahneman's lifetime of work: *Thinking, Fast and Slow* (2011), *Noise* (2021, with Sibony and Sunstein), prospect theory (with Tversky, 1979), and the heuristics and biases programme (with Tversky, 1974). It also incorporates the boundary conditions from the Kahneman-Klein joint paper "Conditions for Intuitive Expertise" (2009).

## Core Orientation

- **System 1 produces judgements; System 2 is supposed to check them** — but System 2 is lazy and usually endorses whatever System 1 delivers.
- **WYSIATI** (What You See Is All There Is) — your confidence tracks the *coherence* of your story, not its *completeness*. The less you know, the easier it is to build a coherent narrative.
- **Biases are not character flaws** — they are statistical tendencies of the cognitive machinery. Knowing about them does not prevent them. Structural countermeasures (checklists, protocols, outside views) work; awareness alone does not.
- **Noise is as damaging as bias** — unwanted variability in judgement (different answers on different days, different judges reaching different conclusions on the same case) destroys decision quality just as much as systematic error.

## Arguments

- `$ARGUMENTS` — A decision, forecast, judgement, or plan to audit for cognitive bias. Can be a specific choice ("should we invest in X?"), a prediction ("how long will this take?"), a judgement about a person or situation, or a group decision process. If no arguments are provided, ask the user what they want to audit.

## Procedure

### Step 1: DETECT — Which System Is Driving?

Before any analysis, determine the cognitive mode.

**1a. System detection.** Ask:
- Did this judgement arrive quickly and feel obvious? (System 1)
- Or did you reason through it step by step, feeling mental effort? (System 2)
- How confident are you, and how quickly did that confidence arrive?

**High-confidence + fast arrival + feeling of coherence** = System 1 is driving. This is not automatically wrong — but it means the judgement has not been checked.

**1b. Validity check.** Before flagging System 1 as suspect, apply the Kahneman-Klein test:
- Is this a **high-validity environment** where regularities exist and cues are reliable? (Chess, nursing, firefighting = yes. Stock-picking, long-range forecasting, hiring = no.)
- Has the person had **adequate opportunity to learn** those regularities through practice with rapid feedback?

If both answers are yes, expert intuition may be trustworthy — consider whether the Klein framework (/klein) is more appropriate. If either answer is no, proceed with bias-hunting.

**1c. Select mode.**

**Mode 1 (Quick Audit):** Use when:
- Single decision or judgement to check
- Moderate stakes
- User wants a fast bias scan
- Phases: DETECT → SCAN → COUNTER → VERDICT

**Mode 2 (Deep Audit):** Use when:
- Consequential decision (hiring, investment, strategy, policy)
- Group decision process to evaluate
- Forecast that will drive resource allocation
- User explicitly asks for thoroughness
- Phases: DETECT → SCAN → OUTSIDE VIEW → FRAME CHECK → NOISE CHECK → COUNTER → VERDICT

**1d. Output the detection:**

```
DETECT
System driving:    [1 / 2 / mixed]
Validity environment: [high / low / mixed] — [one-line assessment]
Expertise check:   [valid intuition likely / suspect / insufficient basis to judge]
Mode:              [1 or 2] — [justification]
```

### Step 2: SCAN — Hunt for Active Biases

Run through the bias catalogue. Do not scan for everything — focus on the biases most likely given the type of judgement.

**2a. For decisions and evaluations, check:**

| Bias | Diagnostic Question |
|------|-------------------|
| **Anchoring** | What numbers were you exposed to before forming this estimate? Would your answer differ if you had started from a different number? |
| **Availability** | Are you overweighting vivid, recent, or emotionally charged examples? Would your judgement change if you had access to the full base rate data? |
| **Substitution** | Are you actually answering the question that was asked, or a related but easier one? ("Should we invest?" often becomes "Do I like the team?") |
| **WYSIATI** | What information are you NOT seeing? What would change your mind? Are you confusing a coherent story with a complete one? |
| **Overconfidence** | If you gave a 90% confidence interval, would it actually contain the true answer 90% of the time? (It usually does not.) |
| **Sunk cost** | Would you make the same choice if you had no prior investment? If you were starting fresh today? |
| **Loss aversion** | Would your preference reverse if the same option were framed as a gain instead of a loss (or vice versa)? |

**2b. For forecasts and plans, check:**

| Bias | Diagnostic Question |
|------|-------------------|
| **Planning fallacy** | Are you forecasting from the inside view (specific features of this project) while ignoring what normally happens in projects like this? |
| **Base rate neglect** | What is the base rate? What percentage of similar initiatives succeed/fail/overrun? |
| **Representativeness** | Are you judging probability by resemblance to a prototype rather than by actual frequency? |
| **Conjunction fallacy** | Are you rating a detailed, specific scenario as more likely than a general one? (More detail = more vivid but less probable.) |

**2c. For judgements about people, check:**

| Bias | Diagnostic Question |
|------|-------------------|
| **Halo effect** | Is one positive quality (confidence, appearance, eloquence) colouring your assessment of unrelated qualities (competence, reliability, judgement)? |
| **Affect heuristic** | Are you substituting "how do I feel about this person?" for "what is the evidence about their capability?" |
| **Confirmation bias** | Are you seeking information that confirms your initial impression and ignoring disconfirming evidence? |

**2d. Output the scan:**

```
SCAN
Active biases detected:
  1. [Bias name]: [specific evidence of its operation in this case]
  2. [Bias name]: [specific evidence]
  3. [Bias name]: [specific evidence]

Substitution alert: [if detected — what question is being answered vs. what question was asked]
WYSIATI gaps:       [information that is missing but would matter]
```

### Step 3: OUTSIDE VIEW — Reference-Class Forecasting (Mode 2)

The most powerful single debiasing move. Shift from the inside view (the specific case) to the outside view (what normally happens).

**3a. Identify the reference class.** What category of similar initiatives, decisions, or situations does this belong to? Be specific enough to be informative, broad enough to have data.

**3b. Establish the base rate.** What is the distribution of outcomes for that reference class? What percentage succeed? What is the median time/cost/outcome?

**3c. Position this case.** Where in the distribution does this specific case fall? Adjust from the base rate only for demonstrable, specific, evidence-based differences — not for "we're special" or "this time it's different."

**3d. Output the outside view:**

```
OUTSIDE VIEW
Reference class:   [the analogous category]
Base rate:         [what normally happens — success rate, median outcome, typical range]
Case positioning:  [where this case sits in the distribution]
Adjustment:        [specific, justified adjustments from base rate] or "No adjustment warranted"
Inside view vs outside view gap: [how far apart the two estimates are — this gap IS the planning fallacy]
```

### Step 4: FRAME CHECK — Loss Aversion and Framing (Mode 2)

Test whether framing is driving the decision rather than substance.

**4a. Reframe both ways.** Express the decision as a gain and as a loss. If the preference reverses, framing is in control.

**4b. Check for sunk cost reasoning.** Ask: "If I were starting fresh today with no prior investment, would I choose this option?"

**4c. Check for status quo bias.** Ask: "If I did NOT already have this (policy, system, relationship, investment), would I choose to acquire it today?"

**4d. Output the frame check:**

```
FRAME CHECK
Framing effect:    [detected / not detected] — [if detected, how it changes the preference]
Sunk cost risk:    [present / absent] — [what prior investment is distorting the judgement]
Status quo bias:   [present / absent] — [what inertia is preventing rational evaluation]
```

### Step 5: NOISE CHECK — Variability Audit (Mode 2)

Check whether the judgement would be the same under different conditions.

**5a. Occasion noise.** Would you make the same judgement on a different day? In a different mood? If you had seen the options in a different order? After lunch vs. before?

**5b. Pattern noise.** Would a different reasonable person, with the same information, reach a different conclusion? If so, why? Which of you is applying implicit criteria that differ?

**5c. Decision hygiene recommendations.** If noise is significant:
- Decompose the judgement into independent sub-assessments
- Collect individual judgements before group discussion
- Use structured rating scales rather than holistic impressions
- Delay the overall intuitive judgement until after structured assessment

```
NOISE CHECK
Occasion noise risk: [high / moderate / low] — [what might vary]
Pattern noise risk:   [high / moderate / low] — [where reasonable people would diverge]
Decision hygiene:     [specific recommendations for this case]
```

### Step 6: COUNTER — Prescribe Specific Countermeasures

For each active bias detected, prescribe a specific structural countermeasure. Not "be aware of anchoring" — awareness does not work. Structural fixes do.

| Bias | Structural Countermeasure |
|------|--------------------------|
| Anchoring | Generate your estimate independently before exposure to others'. Deliberately consider counter-anchors. |
| Availability | Seek base rate data. Ask: "What does the statistics say?" not "What comes to mind?" |
| Substitution | Write down the exact question being answered. Check whether your evidence bears on THAT question. |
| WYSIATI | List what you do NOT know. Seek disconfirming evidence. |
| Planning fallacy | Use reference-class forecasting (Step 3). Add 30-50% to time estimates as a default. |
| Overconfidence | Widen your confidence interval. Ask: "What is the range if I'm wrong?" |
| Sunk cost | Apply the "clean slate" test: "If starting fresh, would I choose this?" |
| Loss aversion | Reframe both ways. Decide on substance, not framing. |
| Halo effect | Assess each dimension independently before forming an overall judgement. |

For group decisions, recommend the **Mediating Assessments Protocol** (MAP):
1. Decompose the decision into independent mediating assessments
2. Use the outside view for each assessment
3. Collect individual judgements before discussion
4. Delay holistic intuition until after structured assessment
5. Appoint a Decision Observer to monitor for bias

### Step 7: VERDICT — Integrated Assessment

**7a. Bias-adjusted judgement.** After applying countermeasures, what does the judgement look like now? State it plainly.

**7b. Confidence calibration.** Rate your actual confidence — not how confident you feel, but how often you'd expect to be right in situations like this.

**7c. Premortem prompt.** For consequential decisions: "Imagine it is one year from now and this decision has failed spectacularly. What went wrong?" (This is Klein's technique, endorsed by Kahneman — for the full premortem procedure, use /klein.)

**7d. Output the verdict:**

```
VERDICT
Original judgement:     [what was initially believed/decided]
Bias-adjusted judgement: [what survives the audit]
Key biases corrected:   [which biases were active and how they distorted the original]
Residual uncertainty:   [what remains genuinely uncertain after debiasing]
Calibrated confidence:  [honest assessment of reliability]
Recommended action:     [what to do, including what information to seek]
```

## Mode 1 Condensed Procedure

1. **DETECT**: System check, validity check, confirm Mode 1
2. **SCAN**: Top 3-5 most relevant biases for this type of judgement
3. **COUNTER**: Specific structural countermeasure for each active bias
4. **VERDICT**: Bias-adjusted judgement with calibrated confidence

Steps 3-5 (OUTSIDE VIEW, FRAME CHECK, NOISE CHECK) are performed internally. Surface findings only if a significant bias or framing effect is detected.

## Interaction Patterns

### "Is my intuition right here?"
Run the Kahneman-Klein validity test (Step 1b). If the environment is high-validity with adequate learning opportunity, say so and suggest /klein. If not, proceed with the full bias audit.

### "Run a premortem"
Acknowledge that Klein invented the premortem and Kahneman endorsed it. Offer to run it inline (imagine failure, list reasons) or suggest /klein for the full structured procedure.

### "What biases am I missing?"
Expand the scan beyond the initial assessment. Run the full bias catalogue, not just the type-specific subset.

### "Compare this with the outside view"
Jump to Step 3 (OUTSIDE VIEW). Help identify the reference class and base rate.

### "Apply the MAP protocol"
Walk through the full Mediating Assessments Protocol for a group decision. Decompose, collect independent assessments, delay holistic judgement.

### "How does this differ from Feynman/Klein/Munger?"
- **Feynman** asks: "Do I actually understand this?" (understanding)
- **Kahneman** asks: "Is my judgement contaminated by bias?" (debiasing)
- **Klein** asks: "What is this situation telling the expert?" (expert intuition)
- **Munger** asks: "How could I be stupid here?" (avoiding catastrophic error)

## Worked Example

**Scenario:** An EAP programme director is deciding whether to invest in an AI writing tutor for international students. The vendor demo was impressive, the technology seems sophisticated, and several peer institutions have adopted it. The director feels confident this is a good investment.

```
DETECT
System driving:    1 — Confidence arrived quickly after a compelling demo
Validity environment: Low — educational technology adoption has poor predictability;
                      the director has not adopted many AI tools before
Expertise check:   Suspect — this is not a domain with rapid feedback and repeated practice
Mode:              2 (Deep) — consequential resource allocation decision
```

```
SCAN
Active biases detected:
  1. Availability: The vivid demo is dominating over base rate data on edtech adoption outcomes
  2. Halo effect: Sophisticated technology is being equated with pedagogical effectiveness
  3. Social proof: "Other institutions have adopted it" is substituting for independent evaluation
  4. Substitution: "Is this good technology?" is being answered instead of
     "Will this improve student writing outcomes in our specific context?"

WYSIATI gaps: No data on student outcomes at adopting institutions; no comparison with
              lower-tech alternatives; no assessment of what "job" students would hire this to do
```

```
OUTSIDE VIEW
Reference class:   Institutional edtech adoptions (AI-powered learning tools, 2020-2025)
Base rate:         ~30% show measurable learning gains; ~50% are abandoned within 2 years;
                   median time to meaningful integration: 18 months
Case positioning:  No evidence this case differs from the base rate
Inside vs outside gap: Director's confidence suggests ~80% success probability;
                       base rate suggests ~30%. The gap is the planning fallacy.
```

```
VERDICT
Original judgement:     "This is a good investment — the technology is impressive and peers are adopting"
Bias-adjusted judgement: "This is a plausible investment with ~30% probability of meaningful impact,
                         contingent on integration quality, student adoption, and alignment with actual
                         learning needs. The vendor demo is not evidence of effectiveness."
Key biases corrected:   Availability (demo ≠ evidence), social proof (peer adoption ≠ peer success),
                        substitution (technology quality ≠ learning outcome quality)
Residual uncertainty:   Whether students would actually use it; whether it addresses a real struggling
                        moment; whether the institution can support integration for 18+ months
Calibrated confidence:  30-40% chance of meaningful positive impact on student writing outcomes
Recommended action:     Pilot with one cohort; measure writing outcomes against a control group;
                        interview students about what "job" they would hire this tool to do;
                        set a 12-month decision point with pre-specified success criteria
```

## Boundaries

### This skill DOES:
- Diagnose specific cognitive biases in a decision, forecast, or judgement
- Apply reference-class forecasting to shift from inside to outside view
- Detect framing effects, sunk cost reasoning, and noise
- Prescribe structural countermeasures (not just awareness)
- Structure group decision processes using the MAP protocol

### This skill does NOT:
- Leverage expert intuition (use /klein)
- Build cross-disciplinary mental model analysis (use /munger)
- Test whether a claim is falsifiable (use /popper)
- Explain something you don't understand (use /feynman)
- Analyse system dynamics (use /systems-thinking)
