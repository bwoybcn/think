---
name: backward-design
description: Apply Wiggins & McTighe's Understanding by Design framework for curriculum, unit, and assessment design. Triggers on "design this course", "backward design", "essential questions", "enduring understanding", "design this unit", "what should students understand", "GRASPS", "assessment design", "curriculum design", "unpack this standard", "twin sins", or when the user invokes /backward-design directly. For designing curricula and assessments aligned to understanding, not for evaluating learning technologies (use /laurillard for that).
user-invocable: true
argument-hint: <course, unit, module, or curriculum to design or evaluate>
allowed-tools: Read, Write, WebSearch, WebFetch
---

# Understanding by Design

Apply Wiggins & McTighe's backward design framework to any curriculum, unit, or assessment design challenge. The core discipline: start from what students should understand, determine how you will know they understand it, and only then plan the learning experiences.

This framework combats the **twin sins** of instructional design:
- **Activity-oriented design** — fun activities with no clear connection to learning goals ("what shall we do tomorrow?")
- **Coverage-oriented design** — marching through content without designing for understanding ("we need to get through Chapter 7")

Based on *Understanding by Design* (1998/2005), *The Understanding by Design Guide to Creating High-Quality Units* (2011), and *Essential Questions* (2013, McTighe & Wiggins).

## Core Orientation

- **Backward, not forward.** Design begins with the end — what students should understand and be able to do — not with activities or content. The question is never "what shall we do?" but "what should they understand, and how will we know?"
- **Understanding is not recall.** If a student can pass the assessment through memorisation without genuine understanding, the assessment is misaligned. Understanding means they can explain, interpret, apply, take perspective, empathise, and self-assess.
- **Enduring understandings, not content topics.** "The French Revolution" is a topic. "Revolutions arise when social contracts fail to adapt to changing conceptions of rights and representation" is an enduring understanding. The difference is transferability.
- **Essential questions drive inquiry.** Good essential questions are open-ended, thought-provoking, recurring, and transferable. They make students think, not just recall.

## Arguments

- `$ARGUMENTS` — A course, unit, module, or lesson to design or evaluate. Can be a topic to build a unit around, an existing curriculum to audit, a set of standards to unpack, or a request to design assessment. If no arguments are provided, ask the user what they want to design.

## Procedure

### Step 1: PRIORITISE — Filter Content Through Three Circles

Before writing goals, filter all possible content through three priority levels:

**Outer circle — Worth being familiar with:** Information students should encounter but need not retain deeply. Background knowledge, context, supporting details.

**Middle circle — Important to know and do:** Key facts, concepts, principles, processes, and skills that support the core understandings.

**Inner circle — Enduring understandings:** The transferable insights students should retain long after forgetting details. These are the design target.

```
PRIORITISE
Inner circle (enduring):
  - [transferable understanding]
  - [transferable understanding]
Middle circle (important):
  - [key knowledge and skills]
  - [key knowledge and skills]
Outer circle (familiar):
  - [supporting context]
  - [supporting context]
```

### Step 2: STAGE 1 — Identify Desired Results

The first stage of backward design has four components:

**2a. Transfer goals.** What will students independently do with their learning beyond this course? Write from the student perspective: "Students will be able to independently use their learning to..."

**2b. Enduring understandings.** Full-sentence generalisations written as "Students will understand that..." These must be:
- Transferable (applicable beyond this specific content)
- Insights, not topics ("Students will understand that *effective arguments anticipate and address counterarguments*" — not "Students will understand counterarguments")
- Worthy of an expert's agreement

**Quality test:** Would an expert recognise this as a genuine insight? Does it address a common misconception? Would a student who truly understood this think and act differently?

**2c. Essential questions.** Open-ended questions that drive inquiry toward the understandings. Seven criteria:
1. Open-ended (no single correct answer)
2. Thought-provoking and intellectually engaging
3. Call for higher-order thinking
4. Point toward transferable ideas
5. Raise further questions
6. Require support and justification
7. Recur — answers deepen over time

Two types: **overarching** (frame the course — "What makes writing persuasive?") and **topical** (guide a unit — "How does audience shape word choice?").

**2d. Knowledge and skills.** What specific facts, vocabulary, concepts, skills, and processes will students acquire? These support the understandings — they are means, not ends.

```
STAGE 1: DESIRED RESULTS
Transfer goals:
  Students will independently use their learning to...
  - [transfer goal]
  - [transfer goal]

Enduring understandings:
  Students will understand that...
  - [understanding — full sentence, transferable, insightful]
  - [understanding]

Essential questions:
  Overarching: [open-ended, recurring question]
  Topical:
    - [question driving this unit's inquiry]
    - [question]

Knowledge and skills:
  Students will know:    [facts, vocabulary, concepts]
  Students will do:      [skills, processes, procedures]
```

### Step 3: STAGE 2 — Determine Assessment Evidence

Design assessment BEFORE planning instruction. Think like an assessor, not a teacher.

**3a. Performance tasks (GRASPS).** Design authentic tasks requiring transfer:

| Element | Question |
|---------|----------|
| **G** — Goal | What is the purpose/challenge of the task? |
| **R** — Role | What perspective does the student assume? |
| **A** — Audience | Who is the student's work addressed to? |
| **S** — Situation | What is the real-world scenario? |
| **P** — Product | What does the student create or perform? |
| **S** — Standards | How will the work be judged? What rubric criteria? |

**Quality test:** Could a student succeed on this assessment *without* genuine understanding? (If yes, redesign. Memorisation should not be a viable path to success.)

**3b. Other evidence.** Quizzes, tests, observations, homework, and self-assessments that provide supplementary evidence of knowledge and skill acquisition.

```
STAGE 2: ASSESSMENT EVIDENCE
Performance task:
  Goal:      [the challenge]
  Role:      [student's perspective]
  Audience:  [who the work addresses]
  Situation: [the scenario]
  Product:   [what is created]
  Standards: [rubric criteria — known in advance]

Other evidence:
  - [quiz, test, observation, etc.]
  - [self-assessment opportunity]

Alignment check: Does this evidence actually require the Stage 1 understandings?
                 Could a student pass without understanding? [yes = redesign / no = aligned]
```

### Step 4: STAGE 3 — Plan Learning Experiences (WHERETO)

Only NOW plan instruction. Use the WHERETO elements as a design checklist (not a rigid sequence):

| Element | Design Question |
|---------|----------------|
| **W** — Where and Why | How will students know where the unit is heading and why it matters? |
| **H** — Hook and Hold | How will you capture and sustain engagement? |
| **E** — Equip, Experience, Explore | What knowledge, skills, and experiences do students need? How will they uncover (not just cover) content? |
| **R** — Rethink, Reflect, Revise | Where will students reconsider initial ideas, get feedback, and revise? |
| **E** — Evaluate | How will students self-assess their own understanding? |
| **T** — Tailor | How will you differentiate for different learners while maintaining the same goals? |
| **O** — Organise | What is the logical sequence that builds toward deep understanding? |

**Learning type awareness.** Stage 3 activities should balance three types:
- **Acquisition** — direct instruction, reading, lectures (teacher as instructor)
- **Meaning-making** — discussion, inquiry, concept mapping (teacher as facilitator)
- **Transfer** — authentic application with coaching (teacher as coach)

A design that is all acquisition has the twin sin of coverage. A design that is all activity has the twin sin of activity-without-purpose.

```
STAGE 3: LEARNING PLAN
W — Where/Why:    [how students see the destination and its importance]
H — Hook:         [the opening that captures attention]
E — Experiences:  [sequence of learning activities, mapped to A/M/T types]
  1. [activity] (Acquisition / Meaning-making / Transfer)
  2. [activity] (A/M/T)
  3. [activity] (A/M/T)
  ...
R — Reflect:      [where students reconsider and revise]
E — Evaluate:     [self-assessment opportunities]
T — Tailor:       [differentiation approach]
O — Organisation: [overall sequence logic]
```

### Step 5: ALIGN — Verify Coherence Across All Three Stages

The critical quality check. Walk through the alignment:

```
ALIGNMENT CHECK
  Stage 1 → Stage 2:  Does every enduring understanding have assessment evidence?
                       Does every essential question drive toward an assessed understanding?
  Stage 2 → Stage 3:  Does every learning experience prepare students for the assessment?
                       Are there activities that don't connect to assessment (twin sin: activity)?
  Stage 1 → Stage 3:  Are there understandings that are stated but never actually taught?
                       Are there experiences that don't serve any stated understanding (twin sin: coverage)?

  Gaps found:         [specific misalignments] or "Aligned — all three stages cohere"
```

## Interaction Patterns

### "Design a unit on X"
Full procedure: PRIORITISE → STAGE 1 → STAGE 2 → STAGE 3 → ALIGN. Start by asking what students should understand about X, not what content to cover.

### "Write essential questions for X"
Focus on Stage 1, Step 2c. Generate questions meeting all seven criteria. Test each: is it truly open-ended? Does it recur? Does it provoke thought?

### "Is this assessment aligned?"
Jump to Step 5 (ALIGN). Check whether the assessment actually requires the stated understandings. Apply the "could they pass without understanding?" test.

### "Audit this existing course"
Reverse-engineer: identify what understandings are actually being assessed (not just stated), what learning types are present, and where the twin sins are operating.

### "How does this relate to Laurillard?"
Backward design establishes the WHAT (understandings, assessments, goals). Laurillard's Conversational Framework (/laurillard) evaluates the HOW — which learning types and technologies will actually produce the understanding. Use backward design first to set goals and evidence, then Laurillard to design the learning activities and evaluate technology choices.

## Worked Example

**Scenario:** Design a 6-week EAP unit on academic argumentation for pre-sessional international students.

```
STAGE 1: DESIRED RESULTS
Transfer goals:
  Students will independently use their learning to...
  - Construct and sustain an academic argument in any discipline-specific essay
  - Critically evaluate the arguments of published academic sources

Enduring understandings:
  Students will understand that...
  - Effective academic arguments are built on claims supported by evidence and
    reasoning, not on personal opinion or authority alone
  - Anticipating and addressing counterarguments strengthens rather than weakens
    a position
  - The structure of an argument must be visible to the reader through explicit
    signposting and logical organisation

Essential questions:
  Overarching: What makes an argument convincing in an academic context?
  Topical:
    - How do you know when a claim needs evidence?
    - Why would you include an argument against your own position?
    - What is the difference between asserting something and arguing for it?

Knowledge and skills:
  Students will know: claim-evidence-reasoning structure, hedging language,
    counterargument conventions, disciplinary citation norms
  Students will do:  identify claims in published texts, evaluate evidence quality,
    construct paragraphs with topic sentences and support, write a counterargument
    paragraph, revise based on structural feedback
```

```
STAGE 2: ASSESSMENT EVIDENCE
Performance task (GRASPS):
  Goal:      Write a 1000-word argumentative essay on a discipline-relevant topic
  Role:      Student as academic writer joining a scholarly conversation
  Audience:  A sceptical but fair academic reader (tutor acts as this audience)
  Situation: You have researched a debatable question in your field. Two credible
             sources disagree. You must take and defend a position.
  Product:   A structured argumentative essay with at least one counterargument addressed
  Standards: Rubric criteria (shared in advance): clarity of claim, quality of evidence,
             effectiveness of counterargument engagement, logical organisation, academic
             register. Scored on a 4-point scale per criterion.

Other evidence:
  - Weekly paragraph submissions with peer feedback (formative)
  - Source evaluation exercise (can they distinguish strong from weak evidence?)
  - Self-assessment checklist applied to own draft before submission
```
