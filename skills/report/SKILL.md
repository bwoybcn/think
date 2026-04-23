---
name: report
description: Produce a structured, shareable report by running a Think framework sequence on a document, situation, or proposal. Triggers on "write a report on", "analyse this document", "produce a report", "policy analysis", "strategy evaluation", "course review", "technology assessment", "decision brief", or when the user invokes /report directly. For producing structured outputs that non-technical stakeholders can read — committee papers, evaluation reports, decision briefs.
user-invocable: true
argument-hint: <document, situation, or proposal to analyse> [--type policy|strategy|course|technology|decision]
allowed-tools: Read, Write, Edit, Bash, WebSearch, WebFetch
---

# Think Report Generator

Produce a structured, shareable report by running a Think framework sequence against a document, situation, or proposal. The output is designed for stakeholders who will never use Claude Code — committee members, heads of department, leadership teams, external reviewers.

This skill chains the underlying Think frameworks in pre-configured sequences and formats the output as a professional report. The thinking is rigorous; the output is readable.

## Arguments

- `$ARGUMENTS` — The document, situation, or proposal to analyse. Can be a file path, pasted text, or a description. Optionally specify a report type with `--type`:
  - `policy` — Policy/guidance document analysis
  - `strategy` — Strategy document evaluation
  - `course` — Course or programme design review
  - `technology` — Technology adoption assessment
  - `decision` — High-stakes decision brief

If no type is specified, infer the most appropriate from the input.

## Report Types

### 1. POLICY ANALYSIS

**Sequence:** Kahneman (bias audit) → Laurillard (learning design evaluation) → Popper (testability of claims)

**When to use:** Evaluating institutional guidance, policy documents, regulatory frameworks, or committee papers. Produces the kind of analysis demonstrated on the GenAI Guidance 2026-27.

**Report structure:**

```
POLICY ANALYSIS REPORT
══════════════════════
Document:     [title]
Date:         [today]
Frameworks:   Kahneman (bias audit) → Laurillard (learning design) → Popper (testability)

EXECUTIVE SUMMARY
[3-4 sentences: what the document does well, the structural problems found, the core recommendation]

1. BIAS AUDIT (Kahneman)
   1.1 Biases detected
       [For each: name, specific evidence in the document, impact on the document's quality]
   1.2 WYSIATI gaps
       [What information is missing that should be present]
   1.3 Framing effects
       [How the document's framing shapes reader conclusions]

2. LEARNING DESIGN EVALUATION (Laurillard)
   2.1 Learning type distribution
       [Map activities to the six learning types; calculate proportions]
   2.2 Conversational cycle analysis
       [Which cycles are complete, partial, or broken]
   2.3 Fundamental gap
       [What learning the document claims to support vs. what it actually designs for]

3. TESTABILITY OF CLAIMS (Popper)
   3.1 Claims table
       [For each key claim: the claim | falsifiable? | what would refute it | verdict]
   3.2 Unfalsifiable language
       [Specific phrases that sound empirical but are compatible with any outcome]

4. RECOMMENDATIONS
   [3-5 specific, actionable recommendations with rationale from the three lenses]
```

---

### 2. STRATEGY EVALUATION

**Sequence:** Rumelt (bad strategy detection + kernel) → Martin (choice coherence + WWHTBT)

**When to use:** Evaluating departmental strategic plans, institutional strategies, programme-level strategies, or team direction documents. Tests whether a strategy is genuine or aspirational word salad.

**Report structure:**

```
STRATEGY EVALUATION REPORT
══════════════════════════
Document:     [title]
Date:         [today]
Frameworks:   Rumelt (kernel analysis) → Martin (choice cascade)

EXECUTIVE SUMMARY
[3-4 sentences: is this genuine strategy or bad strategy? What is the crux?]

1. BAD STRATEGY SCAN (Rumelt)
   1.1 Hallmark check
       Fluff:                [found / clean — with examples]
       Challenge named:      [yes / no — what is or isn't identified]
       Goals as strategy:    [yes / no — which "strategies" are actually goals]
       Objective quality:    [focused / dog's dinner / blue sky]
   1.2 Overall assessment
       [Bad strategy present / strategy absent / genuine strategy detected]

2. KERNEL ANALYSIS (Rumelt)
   2.1 Diagnosis
       [Does the document name the real challenge? What is the crux?]
   2.2 Guiding policy
       [Is there an actual approach, or just goals and values?]
   2.3 Coherent actions
       [Are actions coordinated and mutually reinforcing?]
   2.4 Coherence check
       [Do the three parts hold together?]

3. CHOICE CASCADE (Martin)
   3.1 Winning aspiration — [stated / absent / vague]
   3.2 Where to play — [specific choices / everything / unclear]
   3.3 How to win — [specific advantage / generic / absent]
   3.4 Capabilities — [identified / assumed / not addressed]
   3.5 Management systems — [specified / not addressed]
   3.6 Cascade coherence
       [Does each answer reinforce every other?]

4. WHAT WOULD HAVE TO BE TRUE
   [For the strategy's core claims: conditions that must hold, confidence level, tests]

5. RECOMMENDATIONS
   [3-5 specific recommendations: what to sharpen, what to add, what to cut]
```

---

### 3. COURSE DESIGN REVIEW

**Sequence:** Jobs-to-be-Done (what job does this course do?) → Backward Design (are goals, assessment, and activities aligned?) → Laurillard (does the design support genuine learning?)

**When to use:** Reviewing or redesigning a course, module, or programme. Evaluates from student demand through curriculum design to learning activity quality. Works for periodic reviews, validation events, new programme design, or responding to poor NSS/evaluation scores.

**Report structure:**

```
COURSE DESIGN REVIEW
════════════════════
Course:       [title and level]
Date:         [today]
Frameworks:   JTBD (demand) → Backward Design (alignment) → Laurillard (learning quality)

EXECUTIVE SUMMARY
[3-4 sentences: what job does this course do, is it designed for understanding, does the learning design work?]

1. DEMAND ANALYSIS (Jobs-to-be-Done)
   1.1 Primary job
       "When I [situation], I want to [motivation], so I can [outcome]"
   1.2 Three dimensions
       Functional: [what students need to get done]
       Emotional:  [how they want to feel]
       Social:     [how they want to be perceived]
   1.3 Forces of progress
       Push: [what drives students toward this course]
       Pull: [what attracts them]
       Anxiety: [what holds them back]
       Inertia: [what keeps them in their current situation]
   1.4 Competing hires
       [What else are students hiring/firing for this job?]
   1.5 Non-consumption
       [Who has this job but isn't enrolling — and why?]

2. CURRICULUM ALIGNMENT (Backward Design)
   2.1 Desired results audit
       Transfer goals:          [present / absent / vague]
       Enduring understandings: [genuine insights / topics / missing]
       Essential questions:     [open-ended / closed / absent]
   2.2 Assessment evidence
       Performance tasks:       [authentic / traditional / misaligned]
       "Could they pass without understanding?" test: [yes = problem / no = aligned]
   2.3 Stage 1-2-3 alignment
       [Gaps between goals, assessment, and learning activities]

3. LEARNING DESIGN QUALITY (Laurillard)
   3.1 Learning type distribution
       Acquisition: [X%] | Inquiry: [X%] | Discussion: [X%]
       Practice: [X%] | Collaboration: [X%] | Production: [X%]
   3.2 Imbalances and gaps
       [Which types are overrepresented or missing]
   3.3 Broken conversations
       [Which feedback cycles are incomplete]

4. RECOMMENDATIONS
   [Prioritised by impact: demand-side fixes, alignment fixes, learning design fixes]
```

---

### 4. TECHNOLOGY ASSESSMENT

**Sequence:** Kahneman (bias audit on the adoption decision) → Laurillard (does it support learning?) → Popper (are the vendor/institutional claims testable?)

**When to use:** Evaluating whether to adopt a learning technology, AI tool, platform, or digital resource. Produces the kind of analysis needed before a procurement decision or institutional rollout.

**Report structure:**

```
TECHNOLOGY ASSESSMENT REPORT
════════════════════════════
Technology:   [name and type]
Date:         [today]
Frameworks:   Kahneman (decision bias) → Laurillard (learning evaluation) → Popper (claim testing)

EXECUTIVE SUMMARY
[3-4 sentences: should we adopt this? What does it actually support? What is untested?]

1. DECISION BIAS AUDIT (Kahneman)
   1.1 System driving the decision
       [Is enthusiasm System 1 (fast, demo-driven) or System 2 (evidence-based)?]
   1.2 Active biases
       [Availability, halo effect, social proof, substitution — with evidence]
   1.3 Outside view
       Reference class: [what normally happens when institutions adopt similar tools]
       Base rate: [success/failure rate for comparable adoptions]
   1.4 WYSIATI
       [What evidence is missing from the decision?]

2. LEARNING DESIGN EVALUATION (Laurillard)
   2.1 Learning types supported
       [Which of the six types does this technology enable?]
   2.2 Conversational cycles
       Discursive: [supported / not] — [can the student articulate back?]
       Practice:   [supported / not] — [is there intrinsic feedback?]
       Reflective: [supported / not] — [does it connect theory and practice?]
       Peer:       [supported / not] — [does it enable peer learning?]
   2.3 Media type classification
       [Narrative / Interactive / Communicative / Adaptive / Productive]
   2.4 Gaps
       [What parts of the learning conversation this technology cannot support]
   2.5 Complementary needs
       [What human/other activities must fill the gaps]

3. CLAIM TESTING (Popper)
   3.1 Vendor/institutional claims
       [For each key claim: the claim | falsifiable? | severe test | verdict]
   3.2 Evidence quality
       [What evidence exists? Is it independent? Is it from comparable contexts?]
   3.3 What would change our mind?
       [Pre-specified failure criteria for a pilot]

4. RECOMMENDATIONS
   [Adopt / pilot with conditions / reject — with specific rationale]
   [If pilot: pre-specified success criteria, timeline, comparison design]
```

---

### 5. DECISION BRIEF

**Sequence:** Munger (inversion + latticework) → Kahneman (bias audit) → Klein (premortem)

**When to use:** A high-stakes decision that will be difficult to reverse — hiring, partnership, major investment, restructuring, programme closure, strategic pivot. Produces a document that a decision-maker can take to a committee.

**Report structure:**

```
DECISION BRIEF
══════════════
Decision:     [what is being decided]
Date:         [today]
Frameworks:   Munger (inversion) → Kahneman (bias audit) → Klein (premortem)

EXECUTIVE SUMMARY
[3-4 sentences: the decision, the key risk, the recommendation]

1. INVERSION ANALYSIS (Munger)
   1.1 Failure modes
       [3-5 specific ways this decision could produce disaster]
   1.2 Active threats
       [Which failure modes are currently present or plausible]
   1.3 Circle of competence
       [What falls inside/outside our genuine understanding]
   1.4 Latticework scan
       Incentives:     [who benefits, principal-agent issues]
       Second-order:   [consequences of consequences]
       Base rates:     [outside view — what normally happens]
       Competitive:    [defensibility, moat]
   1.5 Lollapalooza check
       [Are multiple biases converging? Alert level]

2. BIAS AUDIT (Kahneman)
   2.1 System driving the decision
       [System 1 or 2? How quickly did confidence arrive?]
   2.2 Active biases
       [Specific biases with evidence from this decision context]
   2.3 Reference-class forecast
       [What the outside view says vs. the inside view]
   2.4 Framing check
       [Would the preference reverse under different framing?]

3. PREMORTEM (Klein)
   3.1 Failure scenario
       "It is [timeframe] from now. This decision has failed completely. Why?"
   3.2 Failure reasons ranked
       [Reason | Likelihood | Impact | Prevention]
   3.3 Previously unrecognised risks
       [Risks that were NOT already in the plan]

4. MARGIN OF SAFETY
   [If our analysis is wrong by 30%, does this still work?]
   [Structural safeguards recommended]

5. RECOMMENDATION
   [Proceed / proceed with conditions / defer / reject]
   [Tripwires: signals that should trigger reassessment]
```

---

## Procedure

### Step 1: Identify the Report Type

If the user specifies `--type`, use that. Otherwise, classify from the input:

| Input signals | Report type |
|---------------|-------------|
| Policy document, guidance, regulations, committee paper | Policy Analysis |
| Strategic plan, departmental direction, institutional strategy | Strategy Evaluation |
| Course, module, programme, curriculum, assessment design | Course Design Review |
| Tool, platform, software, edtech, AI tool, app | Technology Assessment |
| Should we hire/partner/invest/close/restructure | Decision Brief |

### Step 2: Read the Input

If a file path is provided, read the document. If text is pasted, use it directly. If a situation is described, ask clarifying questions to get enough context.

### Step 3: Run the Sequence

Apply each framework in the sequence. For each:
1. Run the framework's full diagnostic procedure
2. Extract the findings relevant to the report section
3. Cross-reference with findings from previous frameworks in the sequence

### Step 4: Produce the Report

Format the output using the report structure for the identified type. The report must:
- Be readable by someone who has never heard of the underlying frameworks
- Lead with an executive summary (3-4 sentences)
- Present findings as observations with evidence, not as framework jargon
- End with specific, actionable recommendations
- Be 2-3 pages when printed (approximately 1,000-1,500 words)

### Step 5: Offer Export

After producing the report in markdown, offer to generate a formatted `.docx` file using the same styling as the GenAI Guidance Analysis (Calibri, structured headings, tables, professional formatting).

## Interaction Patterns

### "Analyse this document"
Infer the report type from the document content. Confirm with the user before proceeding.

### "Write a report on [X] using [specific frameworks]"
Use the specified frameworks instead of the default sequence for the report type.

### "Make it shorter / longer"
Adjust depth. Shorter = executive summary + recommendations only. Longer = full framework output with all diagnostic detail.

### "I need this for a committee"
Emphasise the executive summary and recommendations. Use formal register. Include a "for decision" or "for information" marker at the top.

### "Can you also produce the docx?"
Generate a professionally formatted .docx using python-docx with the same styling conventions (Calibri, structured headings, dividers, tables).
