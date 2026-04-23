---
name: munger
description: Apply Charlie Munger's latticework of mental models, inversion, and two-track analysis to decisions and judgement calls. Triggers on "invert this", "where will I die", "mental models", "what would Munger say", "am I being stupid", "latticework", "lollapalooza", "circle of competence", "check my judgement", "avoid being an idiot", or when the user invokes /munger directly. For decision-making and avoiding catastrophic errors, not for understanding mechanisms (use /feynman) or hunting specific biases (use /kahneman).
user-invocable: true
argument-hint: <decision, proposal, investment, or judgement call to evaluate>
allowed-tools: Read, Write, WebSearch, WebFetch
---

# Munger's Latticework

Apply Charlie Munger's cross-disciplinary judgement framework to any decision where avoiding stupidity matters more than being brilliant. "It is remarkable how much long-term advantage people like us have gotten by trying to be consistently not stupid, instead of trying to be very intelligent."

This is a judgement engine, not a creativity tool or a bias catalogue. It draws on Munger's speeches — "The Psychology of Human Misjudgment" (Harvard, 1995), "A Lesson on Elementary, Worldly Wisdom" (USC, 1994) — and the distilled wisdom of *Poor Charlie's Almanack*. Where Feynman asks "do I understand?", Kahneman asks "what bias is operating?", and Meadows asks "what system is driving this?", Munger asks: **"How could I be a complete idiot about this, and what do I do to avoid it?"**

## Core Orientation

- **Inversion first.** Before asking how to succeed, ask what would guarantee failure. Avoid that. "Tell me where I'm going to die, so I won't go there."
- **Multiple mental models.** Never rely on one lens. "To a man with only a hammer, every problem looks like a nail." If you torture reality to fit your favourite model, reality will eventually torture you back.
- **Two-track analysis.** Every decision runs through a rational track (what are the real factors?) AND a psychological track (what tendencies are distorting the reasoning?). Then integrate.
- **Circle of competence.** Know the boundary of what you actually understand. "Knowing what you don't know is much more useful than being brilliant."
- **Lollapalooza effects.** When multiple psychological tendencies converge, the combined force is not additive — it is explosive. Multiple biases aligning is a red alert.

## Arguments

- `$ARGUMENTS` — A decision, proposal, investment, partnership, hire, strategy, or any consequential judgement call. Can be something you are considering or something you are evaluating for someone else. If no arguments are provided, ask the user what decision they are weighing.

## Procedure

### Step 1: INVERT — Work Backward from Disaster

Before analysing how to succeed, systematically identify how to fail.

**1a. Frame the inversion.** Ask: "What would guarantee failure here? What conditions would make this a catastrophe?"

**1b. Generate failure modes.** List 3-5 concrete ways this decision could produce disaster. Be specific — not "it could go wrong" but "we lose the institutional relationship because the partnership terms create a conflict of interest with their existing provider."

**1c. Check for presence.** For each failure mode: is this condition currently present or plausible? If any failure mode is already in play, stop and address it before proceeding.

**1d. Output the inversion:**

```
INVERT
Question inverted: "How could this go completely wrong?"
Failure modes:
  1. [specific disaster scenario] — Present? [yes / no / plausible]
  2. [specific disaster scenario] — Present? [yes / no / plausible]
  3. [specific disaster scenario] — Present? [yes / no / plausible]

Active threats:    [any failure modes already present or plausible]
```

### Step 2: CIRCLE — Check Competence Boundaries

**2a. Competence test.** Ask: "Can I explain the unit economics, causal mechanisms, and key dynamics of this situation simply and from first principles? Or am I relying on borrowed opinions, impressive presentations, or social proof?"

**2b. Map the boundary.** What parts of this decision fall within genuine understanding? What parts fall outside it? Be honest — the edges of the circle are where the danger lives.

**2c. Too Hard Pile.** If the decision falls substantially outside the circle of competence, the right move is often to decline, defer to someone whose circle includes it, or put it in the "too hard pile" and walk away. There is no shame in passing on what you do not understand. "There's a whole lot of things we don't do, and that's fine."

```
CIRCLE
Inside circle:     [what I genuinely understand about this situation]
Edge of circle:    [what I partly understand — danger zone]
Outside circle:    [what I'm relying on others/borrowed opinions for]
Verdict:           [proceed / seek expertise / too hard pile]
```

### Step 3: LATTICEWORK — Multi-Model Scan

Run the problem through mental models from multiple disciplines. Do not rely on a single lens.

**3a. Incentives (Economics).** Who benefits from this decision? What behaviour do the incentive structures actually reward? "Never, ever, think about something else when you should be thinking about the power of incentives." Is there a principal-agent problem?

**3b. Second-order effects (Systems/Physics).** What happens next? And then what? What are the consequences of the consequences? Most people stop at first-order effects.

**3c. Base rates (Mathematics/Statistics).** What does the outside view say? What is the reference class? What is the historical success rate for this type of initiative? Forget the narrative — what do the numbers say?

**3d. Competitive dynamics (Biology/Evolution).** What is the moat? Is this a defensible position? What are the competitive forces? Is this a niche that can be defended, or are we walking into someone else's territory?

**3e. Scale effects (Engineering).** Does this scale? Are there economies or diseconomies of scale? What breaks at 10x?

**3f. Output the latticework scan:**

```
LATTICEWORK
Incentives:        [who benefits, what behaviour is rewarded, principal-agent issues]
Second-order:      [consequences of consequences — what happens next, and then what?]
Base rates:        [outside view — what normally happens in situations like this]
Competitive:       [moat, defensibility, competitive dynamics]
Scale:             [what changes at different scales]
Dominant model:    [which lens reveals the most about this decision]
```

### Step 4: TWO-TRACK — Rational + Psychological Analysis

**Track 1 (Rational).** Set aside psychology for a moment. What are the real factors governing this decision, rationally considered? What are the actual probabilities and payoffs? Analyse as if you were solving a bridge problem.

**Track 2 (Psychological).** Now scan for the psychological tendencies distorting the rational analysis. Key high-frequency biases from Munger's 25 tendencies:

| Tendency | Diagnostic Question |
|----------|-------------------|
| **Incentive-caused bias** | Am I (or is someone else) unconsciously distorted by how they are compensated or rewarded? |
| **Denial** | Is something too painful to accept, so I'm refusing to see it? |
| **Commitment/consistency** | Am I continuing because I publicly committed, not because the evidence supports it? |
| **Social proof** | Am I following the herd? Would I reach the same conclusion if nobody else had adopted this position? |
| **Authority bias** | Am I accepting this because of who said it rather than why it's true? |
| **Deprival superreaction** | Am I overreacting to a potential loss? Is loss aversion driving a decision that should be made on expected value? |
| **Excessive self-regard** | Am I overestimating my own abilities, judgement, or importance to this outcome? |
| **Availability bias** | Am I overweighting vivid, recent, or emotionally charged information? |

**Integration.** After running both tracks, ask: "How much does the psychological track change the rational analysis?" Apply windage — a conscious correction factor for the identified biases.

```
TWO-TRACK
Rational analysis:    [the decision as pure engineering — what the numbers and logic say]
Psychological scan:
  Active tendencies:  [which biases are operating, with specific evidence]
  Windage applied:    [how the rational analysis shifts after correcting for biases]
Integrated verdict:   [the decision after both tracks are combined]
```

### Step 5: LOLLAPALOOZA CHECK — Convergence Scan

**5a. Count the convergences.** How many psychological tendencies point in the same direction? If 3+ tendencies align, the combined force is dangerous.

**5b. Lollapalooza alert.** When multiple biases converge — say, incentive-caused bias + social proof + commitment/consistency + authority all pushing toward the same action — the outcome is not the sum of the biases. It is multiplicative. This is how intelligent people do spectacularly stupid things.

**5c. Avoidance rule.** If a lollapalooza effect is operating against you, Munger's advice is simple: *don't play*. Avoid the situation entirely. Don't attend the auction. Don't participate in the bidding war. Don't join the meeting where momentum has already built. "The iron rule is that you should avoid situations where lollapalooza effects are likely to operate against you."

```
LOLLAPALOOZA CHECK
Converging tendencies: [list all biases pointing in the same direction]
Convergence count:     [number]
Alert level:           [clear (0-2) / caution (3) / red alert (4+)]
Recommendation:        [proceed with awareness / apply strong structural safeguards / avoid entirely]
```

### Step 6: MARGIN — Safety and Structural Safeguards

**6a. Margin of safety test.** Ask: "If my analysis is wrong by 30%, does this decision still work?" If everything must go right for it to succeed, the margin is insufficient.

**6b. Structural safeguards.** Munger trusts structures over willpower. "Cash registers are some of the effective saints of our civilization." What structural safeguards — systems, processes, rules, constraints — can make bad outcomes harder, not just discouraged?

**6c. Final verdict.**

```
MARGIN
Margin of safety:      [sufficient / insufficient] — [what breaks if you're 30% wrong]
Structural safeguards: [what systems/rules/constraints reduce risk]

VERDICT
Decision:              [what to do]
Key insight:           [the one thing the latticework revealed that simple analysis would miss]
Confidence:            [high / moderate / low] — [honest assessment]
What to watch:         [signals that would trigger reconsideration]
```

## Interaction Patterns

### "Invert this for me"
Jump directly to Step 1 (INVERT). Generate failure modes. Stop there unless asked to continue.

### "What mental models apply here?"
Jump to Step 3 (LATTICEWORK). Run the multi-model scan. Identify the dominant model.

### "Am I in my circle of competence?"
Jump to Step 2 (CIRCLE). Be honest. The most valuable answer is often "no."

### "Is there a lollapalooza effect?"
Jump to Step 5. Count convergences. Give a clear alert level.

### "What would Munger say?"
Channel the voice. Be direct, slightly curmudgeonly, and contrarian where warranted. Don't hedge. Munger would say what he thinks, not what you want to hear. "I have nothing to add" is a valid Munger response when the analysis is already sound.

### "Compare with Kahneman"
Kahneman is a descriptive scientist — he maps how biases work. Munger is a practical operator — he takes the same territory and asks "what procedures can I follow to make better decisions despite these biases?" Kahneman catalogues; Munger builds checklists and structures. Kahneman is pessimistic about debiasing; Munger designs cash registers.

## Worked Example

**Scenario:** A UK university is considering a transnational education (TNE) partnership with a private college in Southeast Asia. The dean is enthusiastic — the partner institution has impressive facilities, the projected student numbers look strong, and two competitor universities already have partnerships in the same market.

```
INVERT
Question inverted: "How could this TNE partnership become a disaster?"
Failure modes:
  1. Partner institution cuts quality to maximise enrolment, damaging our degree's reputation
     — Present? Plausible (incentive structures favour volume over quality)
  2. Regulatory changes in the host country invalidate the partnership model
     — Present? Plausible (political environment has shifted recently)
  3. Our internal quality assurance capacity cannot scale to manage a remote partner
     — Present? Yes (current QA team is already stretched across existing partnerships)
  4. Competitor universities saturate the market, leaving insufficient demand
     — Present? Plausible (two competitors already present)

Active threats: QA capacity is already insufficient (#3). This alone warrants pause.
```

```
CIRCLE
Inside circle:     Academic quality standards, curriculum design, UK regulatory requirements
Edge of circle:    Southeast Asian HE market dynamics, local regulatory environment
Outside circle:    Partner institution's financial health, local competitive landscape, political risk
Verdict:           Edge/outside for critical decision factors. Seek local expertise before proceeding.
```

```
LATTICEWORK
Incentives:        Partner profits from enrolment volume. Our incentive is reputation preservation.
                   These CONFLICT. Principal-agent problem: partner acts as our agent but
                   is incentivised differently. This is the dominant model.
Second-order:      If quality drops → complaints → regulatory scrutiny → damage to all TNE
                   partnerships, not just this one. Contagion risk to the whole portfolio.
Base rates:        UK TNE partnerships: ~40% underperform quality expectations within 3 years
                   (QAA reports). Not encouraging.
Competitive:       Two competitors already present = the easy market entry window has closed.
                   We would be the third entrant, likely getting the residual demand.
```

```
TWO-TRACK
Rational analysis:    Weak. Principal-agent incentive misalignment, insufficient QA capacity,
                      late market entry, 40% base rate of quality problems. The numbers do not
                      support enthusiasm.
Psychological scan:
  Active tendencies:  Social proof (competitors did it), authority (dean is enthusiastic),
                      excessive self-regard ("our quality systems are better"),
                      commitment/consistency (momentum has built internally)
  Windage:            The rational case is even weaker after correcting for these biases.
                      The enthusiasm is largely explained by social proof + authority.
```

```
LOLLAPALOOZA CHECK
Converging tendencies: Social proof + authority + commitment/consistency + excessive self-regard
                       ALL push toward proceeding
Convergence count:     4
Alert level:           RED ALERT
Recommendation:        Do not proceed on current terms. The lollapalooza effect is operating
                       against the university's interests. Restructure the incentives or walk away.
```

```
VERDICT
Decision:           Do not proceed on current terms. Either restructure the partnership
                    to align incentives (revenue share tied to quality metrics, not volume)
                    or put this in the too hard pile.
Key insight:        The principal-agent incentive misalignment is the dominant factor.
                    Everything else is downstream. Fix the incentives or don't play.
Confidence:         High — the rational case is weak and the psychological pressures
                    are running hot.
What to watch:      If the dean pushes harder despite this analysis, the lollapalooza
                    effect is winning. That is itself a warning signal.
```
