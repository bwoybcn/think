---
name: laurillard
description: Apply Diana Laurillard's Conversational Framework to evaluate pedagogical tools, audit learning designs, and ensure learning activities support genuine dialogue. Triggers on "evaluate this tool for learning", "learning types", "conversational framework", "is this just acquisition", "audit this course design", "what kind of learning", "does this technology support learning", "learning design audit", "six learning types", or when the user invokes /laurillard directly. For evaluating how learning happens, not for designing what to teach (use /backward-design for that).
user-invocable: true
argument-hint: <learning tool, course design, or technology to evaluate>
allowed-tools: Read, Write, WebSearch, WebFetch
---

# Laurillard's Conversational Framework

Apply Diana Laurillard's Conversational Framework to evaluate whether a learning design, technology, or pedagogical approach actually supports learning — or merely delivers content. "Knowledge cannot be transmitted; it has to be constructed through a process of dialogue."

This is an evaluation and audit tool. It separates what a technology or activity *claims* to do for learning from what it *actually* supports, by mapping it against the conversational cycles that learning requires.

Based on *Rethinking University Teaching* (1993/2002) and *Teaching as a Design Science* (2012). Operationalised through the UCL Learning Designer tool and the ABC Learning Design methodology.

## Core Orientation

- **Learning is a conversation**, not a transmission. It requires iterative dialogue between teacher concepts and student concepts, between practice environments and student actions, and between experience and reflection.
- **No single technology supports the full conversation.** A lecture supports acquisition. A simulation supports practice. A discussion forum supports dialogue. Evaluating a technology requires asking which parts of the conversation it serves and which it neglects.
- **Six learning types, not one.** Every well-designed course engages students in acquisition, inquiry, discussion, practice, collaboration, and production. A course that is 80% acquisition and 20% assessment has a structural problem — not a content problem.
- **The framework is descriptive, not prescriptive.** It does not tell you which technology to use. It tells you which learning conversations a technology supports, so you can make informed choices about what gaps remain.

## The Six Learning Types

| Type | What the Learner Does | What the Teacher Does | Typical Activities |
|------|----------------------|----------------------|-------------------|
| **Acquisition** | Reads, watches, listens. Receives information. | Presents, narrates, demonstrates. | Lectures, readings, videos, podcasts |
| **Inquiry** | Investigates, explores, researches. Seeks answers. | Guides, sets questions, provides resources. | Research tasks, case studies, data analysis |
| **Discussion** | Articulates, debates, questions, reflects with others. | Facilitates, poses questions, moderates. | Seminars, forums, peer dialogue |
| **Practice** | Applies skills, gets feedback, adapts. Iterates. | Provides tasks with feedback loops. | Exercises, simulations, labs, role-play |
| **Collaboration** | Creates with others, negotiates, co-constructs. | Designs group structures, manages dynamics. | Group projects, co-authored work, peer review |
| **Production** | Creates an artefact that demonstrates understanding. | Provides feedback on the artefact. | Essays, presentations, portfolios, models |

**Critical insight:** Acquisition is the least active type and the most overused. It is necessary but radically insufficient. A student who only acquires has not engaged with the idea, tested it, defended it, or produced anything demonstrating understanding.

## Arguments

- `$ARGUMENTS` — A learning technology, course design, module plan, or pedagogical approach to evaluate. Can be a specific tool ("is this AI writing tutor effective for learning?"), a course design to audit, or a technology adoption decision. If no arguments are provided, ask the user what they want to evaluate.

## Procedure

### Step 1: MAP — Identify Learning Types Present

**1a. Catalogue activities.** List every learning activity in the course/module/tool. For each activity, classify it by learning type (Acquisition, Inquiry, Discussion, Practice, Collaboration, Production).

**1b. Calculate the mix.** What proportion of learning time is allocated to each type?

**1c. Flag imbalances.** A healthy mix engages all six types. Common pathologies:
- **Acquisition-heavy** (>60%): Content delivery without engagement. The most common failure.
- **Missing discussion**: Students never articulate their understanding. The discursive cycle is broken.
- **Missing production**: Students never create artefacts demonstrating what they know.
- **Missing practice**: Students never get iterative feedback on their performance.

```
MAP
Activities and learning types:
  [Activity 1]: [learning type]    [estimated time: X%]
  [Activity 2]: [learning type]    [estimated time: X%]
  ...

Learning type distribution:
  Acquisition:    [X%]
  Inquiry:        [X%]
  Discussion:     [X%]
  Practice:       [X%]
  Collaboration:  [X%]
  Production:     [X%]

Imbalances:       [which types are overrepresented or missing]
```

### Step 2: CONVERSE — Check the Feedback Loops

The Conversational Framework requires iterative cycles, not one-way transmission. For each activity, check whether the conversational loops are complete.

**2a. Discursive cycle.** Is there genuine dialogue about concepts?
- Does the teacher articulate concepts? (Yes in almost all designs.)
- Does the *student* articulate their understanding back? (Often missing.)
- Does the teacher adapt based on the student's articulation? (Rarely present in large classes or online.)

**2b. Practice cycle.** Is there iterative practice with feedback?
- Does the student act within a task environment?
- Does the environment provide *intrinsic* feedback (the activity itself shows results) or only *extrinsic* feedback (someone grades it later)?
- Can the student modify their action and try again?

**2c. Reflective links.** Do students connect theory to practice?
- Is there an explicit opportunity to reflect on how practice relates to concepts?
- Or are the conceptual and practical levels disconnected?

```
CONVERSE
Discursive cycle:    [complete / partial / broken] — [what's missing]
Practice cycle:      [complete / partial / broken] — [what's missing]
Reflective links:    [present / absent] — [where theory and practice connect or don't]
Peer cycles:         [present / absent] — [do students learn from each other?]

Broken conversations: [specific gaps where learning dialogue is incomplete]
```

### Step 3: EVALUATE — Technology Against Framework (when evaluating a tool)

For a specific learning technology, map its capabilities against the framework:

**3a. Which learning types does it support?** Be specific. A video lecture tool supports acquisition. A discussion forum supports discussion. A simulation supports practice. No single tool supports everything.

**3b. Which conversational cycles does it complete?** Does the technology enable the student to articulate back (discursive)? Does it provide intrinsic feedback (practice)? Does it support reflection?

**3c. What gaps remain?** After mapping the technology, what parts of the learning conversation are NOT supported? These gaps must be filled by other activities, technologies, or human interaction.

**3d. Media type classification.** Classify the technology by its learning affordance:
- **Narrative** (text, images) — supports acquisition only
- **Interactive** (quizzes, search) — supports inquiry/practice partially
- **Communicative** (forums, chat) — supports discussion
- **Adaptive** (simulations, responsive systems) — supports practice with intrinsic feedback
- **Productive** (creation tools, editors) — supports production

```
EVALUATE TECHNOLOGY
Tool:              [name]
Learning types supported:
  [type]: [how it supports this type]
  [type]: [how it supports this type]

Conversational cycles:
  Discursive:   [supported / not supported] — [does the student articulate back?]
  Practice:     [supported / not supported] — [is there intrinsic feedback?]
  Reflective:   [supported / not supported] — [does it connect theory and practice?]
  Peer:         [supported / not supported] — [does it enable peer learning?]

Media type:        [narrative / interactive / communicative / adaptive / productive]
Gaps:              [what parts of the conversation this tool cannot support]
Complementary needs: [what else is needed to complete the learning conversation]
```

### Step 4: REDESIGN — Fill the Gaps

Based on the audit, recommend specific changes:

**4a. For missing learning types:** Suggest activities that would add the missing type. Be specific — "add discussion" is too vague. "Add a structured peer feedback session where students articulate their interpretation of [concept] before the tutor provides theirs" is actionable.

**4b. For broken conversations:** Identify where a feedback loop is incomplete and propose how to close it.

**4c. For technology evaluation:** Recommend complementary tools or activities that fill the gaps the technology leaves.

```
REDESIGN
Missing types — additions:
  [type]: [specific activity to add]
  [type]: [specific activity to add]

Broken conversations — repairs:
  [cycle]: [how to complete the feedback loop]

Revised distribution:
  Acquisition: [X%] → [Y%]
  Inquiry: [X%] → [Y%]
  Discussion: [X%] → [Y%]
  Practice: [X%] → [Y%]
  Collaboration: [X%] → [Y%]
  Production: [X%] → [Y%]
```

## Interaction Patterns

### "Is this learning tool any good?"
Run the full EVALUATE procedure (Step 3). Map the tool against learning types and conversational cycles. Be honest about gaps — most tools support 1-2 types at best.

### "Audit this course for me"
Run MAP (Step 1) → CONVERSE (Step 2) → REDESIGN (Step 4). Focus on the learning type distribution and broken conversations.

### "Is this just acquisition?"
Directly check: does the student only receive information, or do they also articulate, practice, produce, discuss, and collaborate? If it's content delivery with a quiz at the end, it is acquisition with minimal assessment — not learning design.

### "How does this connect to backward design?"
Backward design (/backward-design) establishes WHAT students should understand and HOW to assess that understanding. Laurillard evaluates WHETHER the learning activities actually produce that understanding. Use backward design Stage 1-2 first, then Laurillard in Stage 3 to ensure the learning experiences engage all necessary conversational cycles.

### "We're adopting [technology] — what do we need?"
Run EVALUATE (Step 3) to map what the technology supports. Then REDESIGN (Step 4) to identify what human or complementary-tool activities must fill the gaps.

## Worked Example

**Scenario:** An EAP programme is considering adopting an AI-powered essay feedback tool that analyses student essays for grammar, structure, and argumentation, then provides automated written feedback. The programme lead asks: "Will this improve our students' academic writing?"

```
MAP (of current programme before the tool)
Activities and learning types:
  Weekly lectures on academic conventions:     Acquisition    [30%]
  Reading model texts:                         Acquisition    [15%]
  Essay writing (3 per term):                  Production     [25%]
  Tutor written feedback on essays:            Practice       [15%]
  Peer review workshop (once per term):        Collaboration  [10%]
  Office hours for individual questions:       Discussion     [5%]

Learning type distribution:
  Acquisition: 45% | Inquiry: 0% | Discussion: 5% | Practice: 15%
  Collaboration: 10% | Production: 25%

Imbalances: Acquisition-heavy. No inquiry. Minimal discussion. Students rarely
            articulate their understanding of academic writing — they produce
            essays but do not discuss the principles behind them.
```

```
EVALUATE TECHNOLOGY
Tool:              AI Essay Feedback Tool
Learning types supported:
  Practice: Provides automated feedback on submitted essays — student can revise and resubmit
  Acquisition: Feedback text teaches conventions (acts as micro-instruction)

Conversational cycles:
  Discursive:   NOT SUPPORTED — the tool provides feedback but cannot engage in genuine
                dialogue about the student's understanding of argumentation. It cannot ask
                "what did you mean here?" or adapt its explanation based on the student's response.
  Practice:     PARTIALLY SUPPORTED — feedback is provided, but it is extrinsic (a report on
                the essay) rather than intrinsic (the writing process itself revealing the problem).
                The feedback is generic, not adapted to the student's developing understanding.
  Reflective:   NOT SUPPORTED — the tool does not prompt the student to connect feedback to
                principles or to articulate why a revision is an improvement.
  Peer:         NOT SUPPORTED — individual tool, no peer dimension.

Media type:        Interactive (analyses input, provides output) — NOT adaptive (does not
                   respond dynamically to the learner's developing understanding)

Gaps:
  1. No discursive cycle — students receive feedback but never articulate their
     understanding of WHY the feedback is correct
  2. No reflective link — students may revise mechanically (fix the flagged error)
     without understanding the principle
  3. No peer learning — the tool is individual-use only
  4. No inquiry — students are not investigating academic writing, only receiving judgement

Complementary needs:
  The tool handles surface-level feedback (grammar, structure). But learning to argue
  requires discursive engagement — articulating and defending interpretive choices.
  The tool CANNOT replace tutor dialogue or peer discussion. It can supplement them
  by handling mechanical feedback, freeing tutor time for the discursive work only
  humans can do.
```

```
REDESIGN
Missing types — additions:
  Discussion: Add structured pre-essay discussion where students articulate their
    argument plan and receive peer/tutor challenge BEFORE writing
  Inquiry: Add source evaluation activity where students investigate what makes
    evidence persuasive in their discipline (not told — discover through comparison)

Broken conversations — repairs:
  Reflective link: After receiving AI feedback, students write a 100-word reflection:
    "What did the feedback tell me? What principle does this connect to? What will I
    do differently next time?" — this closes the reflective cycle the tool leaves open
  Discursive cycle: Preserve (do not replace) tutor dialogue on argumentation and
    criticality. Use the time freed by AI mechanical feedback for deeper discursive work.

Verdict: The tool is useful for PRACTICE on mechanical skills. It is not useful for
         learning argumentation, which requires discursive and reflective cycles
         the tool cannot support. Adopt it as a complement, not a replacement.
         Redirect freed tutor time to discussion and inquiry, not to cost savings.
```

## Boundaries

### This skill DOES:
- Audit course designs for learning type balance
- Evaluate learning technologies against the Conversational Framework
- Identify which conversational cycles are complete, partial, or broken
- Recommend specific activities to fill learning design gaps
- Classify media types by learning affordance

### This skill does NOT:
- Design curricula, assessments, or learning goals (use /backward-design)
- Evaluate strategic choices (use /rumelt or /martin)
- Analyse system dynamics (use /systems-thinking)
- Edit prose for clarity (use /williams-style)
