---
name: alexander-patterns
description: Apply Christopher Alexander's pattern language framework for design — identifying recurring problems, analysing forces, composing solutions into coherent wholes. Triggers on "pattern language", "what are the forces", "design vocabulary", "composable design", "generative sequence", "recurring design problem", "Alexandrian", "map the forces", "find the pattern here", "design patterns", or when the user invokes /alexander-patterns directly. For design — of spaces, organisations, curricula, processes, or any domain where parts must compose into a coherent whole.
user-invocable: true
argument-hint: <design challenge, recurring problem, or domain to build a pattern language for>
allowed-tools: Read, Write, WebSearch, WebFetch
---

# Alexander's Pattern Language

Apply Christopher Alexander's pattern language framework to any design challenge where parts must compose into a coherent whole. A pattern language is not a catalogue of best practices — it is a generative network of problem-context-solution triples that, when traversed from large to small, produce designs with the quality of life and wholeness that isolated solutions cannot achieve.

This skill operationalises the most actionable parts of Alexander's work: *A Pattern Language* (1977), *The Timeless Way of Building* (1979), and the generative sequences of *The Nature of Order* (2002-2005). Alexander's deeper philosophical commitments — the Quality Without a Name, the fifteen properties of living structure, the claim that wholeness is objective — are acknowledged as the aspiration this framework serves but are not reduced to procedure.

## Core Orientation

- **Patterns are not recipes.** A pattern describes a *field of relationships* that resolves recurring forces in a context. The same pattern is instantiated differently every time. A recipe produces identical outputs; a pattern produces coherent variety.
- **Patterns compose into languages.** A single pattern is a word. A pattern language is a grammar. Large patterns set contexts for smaller ones, creating a coherent whole from parts. A bag of patterns without composition is not a language — it is a glossary.
- **Forces are the heart.** Every pattern exists because of competing tensions that make the problem hard. The forces are what make a naive solution insufficient and a pattern solution necessary. If you cannot name the forces, you do not yet understand the problem.
- **Design unfolds from large to small.** Start with the largest-scale decisions and work inward. Each decision sets the context for smaller decisions. This generative sequence produces coherence that assembling pre-made parts cannot.

## Arguments

- `$ARGUMENTS` — A design challenge, a recurring problem to pattern, a domain to build a pattern language for, or an existing design to evaluate for coherence. Can be architectural, organisational, curricular, process-oriented, or any domain where composition matters. If no arguments are provided, ask the user what they want to design.

## Procedure

### Step 1: SCOPE — Define the Design Domain

**1a. What is being designed?** A curriculum? An organisational structure? A learning space? A process? A platform? Name the domain clearly.

**1b. What scale range matters?** Pattern languages span scales — from the largest decisions to the smallest details. Identify the top and bottom of the scale range for this project.

**1c. What existing patterns might apply?** Are there known pattern languages in this domain? (Software has GoF patterns. Pedagogy has learning design patterns. Organisational design has Mintzberg's configurations.) Start from existing work where possible.

```
SCOPE
Domain:        [what is being designed]
Scale range:   [largest decisions] → [smallest details]
Existing patterns: [known pattern languages in this domain] or "None identified — mining from scratch"
```

### Step 2: MINE — Identify Recurring Problems

**2a. Observe the domain.** Look at existing designs — both successful and failed. What problems recur? What difficulties arise in similar contexts?

**2b. For each recurring problem, name it.** The name should be evocative and memorable. Good pattern names become shared vocabulary: "Window Place" (Alexander), "Observer" (GoF), "Flipped Classroom" (pedagogy), "Scaffolded Release" (EAP).

**2c. Check for genuine recurrence.** A pattern addresses a problem that occurs "over and over again." If the problem is one-off, it is a design decision, not a pattern.

```
MINE
Recurring problems identified:
  1. [problem name] — [brief description of when this problem arises]
  2. [problem name] — [brief description]
  3. [problem name] — [brief description]
  ...
```

### Step 3: FORCE — Analyse the Tensions

For each identified pattern, map the forces — the competing constraints, requirements, and tensions that make the problem hard.

**3a. Name the forces.** What pulls in different directions? What makes a simple solution inadequate?

**3b. Identify the core tension.** Most patterns have one central tension that the solution must resolve. Everything else is secondary.

**3c. Note that forces require judgement.** Alexander never formally defined forces — they are felt tensions, not formalised variables. This is intentional. Forces require situational understanding.

```
FORCE ANALYSIS: [Pattern Name]
Context:       [when and where does this problem arise?]
Problem:       [the recurring difficulty — stated as a headline]
Forces:
  - [force pulling in direction A] ←→ [force pulling in direction B]
  - [force pulling in direction C] ←→ [force pulling in direction D]
Core tension:  [the central trade-off the solution must resolve]
```

### Step 4: RESOLVE — Write the Pattern

Write each pattern in Alexandrian form:

**4a. Name** — evocative, memorable, becomes shared vocabulary.

**4b. Context** — when does this problem arise? What larger patterns set the stage? (Links upward in the language.)

**4c. Problem** — the recurring difficulty, stated as a clear headline.

**4d. Forces** — the tensions that make it hard. (From Step 3.)

**4e. Solution** — the configuration that resolves the forces. Stated as instruction: "**Therefore:** ..." The solution must be abstract enough to apply in many specific situations, concrete enough to act on.

**4f. Consequences** — what new context does this create? What smaller patterns now become relevant? (Links downward in the language.)

```
PATTERN: [Name]
───────────────
Context:       [when this problem arises — links to larger patterns]

Problem:       [the recurring difficulty]

Forces:
  - [tension A ←→ tension B]
  - [tension C ←→ tension D]

Therefore:     [the solution — an instruction, not a description]

Consequences:  [what new context this creates — links to smaller patterns]
```

### Step 5: COMPOSE — Build the Language

Connect patterns into a network. This is what distinguishes a pattern language from a pattern catalogue.

**5a. Establish the scale hierarchy.** Which patterns are large-scale (set contexts for others)? Which are medium? Which are small-scale (fill in details)?

**5b. Map the connections.** Which larger patterns invoke which smaller ones? A large pattern's "Consequences" should reference the smaller patterns that become relevant.

**5c. Check for completeness.** Does the language cover the full scale range? Are there gaps where no pattern addresses a recurring problem?

**5d. Check for coherence.** Do the patterns work together? Could you traverse from the largest to the smallest and produce a coherent design?

```
LANGUAGE MAP
Large-scale patterns:
  [Pattern A] → invokes → [Pattern B], [Pattern C]
  [Pattern B] → invokes → [Pattern D], [Pattern E]
Medium-scale patterns:
  [Pattern D] → invokes → [Pattern F], [Pattern G]
Small-scale patterns:
  [Pattern F], [Pattern G] (terminal — smallest scale)

Gaps:          [where no pattern covers a recurring problem]
Coherence:     [do the patterns reinforce each other?]
```

### Step 6: GENERATE — Unfold the Design

Traverse the language from large to small, making decisions at each scale.

**6a. Start with the largest pattern.** Make the biggest decision first. This sets the context for everything that follows.

**6b. At each step, ask:** Given what I have already decided, which patterns are now relevant? Which forces are active? What resolution strengthens the existing coherence?

**6c. Wholeness check.** At each step, ask: does this decision preserve and strengthen the coherence of what came before? Or does it fragment it? A design that feels alive has this quality — each part reinforces every other part. Alexander called this the Quality Without a Name.

```
GENERATE
Step 1: [largest-scale decision] — applying [Pattern A]
Step 2: [next decision, set by Step 1's consequences] — applying [Pattern B]
Step 3: [decision within the context of Steps 1-2] — applying [Pattern D]
...

Coherence check: Does the emerging design feel like a unified whole,
                 or an assembly of disconnected parts?
```

## Interaction Patterns

### "Help me design X"
Full procedure: SCOPE → MINE → FORCE → RESOLVE → COMPOSE → GENERATE. The design emerges from the generative sequence, not from a specification.

### "What patterns apply here?"
Focus on MINE (Step 2) and FORCE (Step 3). Identify the recurring problems and the forces at play. Reference existing pattern languages if they exist for the domain.

### "Write a pattern for X"
Jump to FORCE (Step 3) → RESOLVE (Step 4). The pattern must include forces — a solution without forces is a "best practice," not a pattern.

### "Build a pattern language for our programme"
Full procedure. The output is a composed language (Step 5) — a network of interconnected patterns spanning the scale range, not a flat list.

### "What's the difference between a pattern and a best practice?"
A best practice is a solution stripped of its reasoning. A pattern preserves the problem, context, and forces — so practitioners can judge when it applies and how to adapt it. "Best practice: use peer review." Pattern: "When students produce academic writing [context], they struggle to evaluate their own work because they cannot adopt the reader's perspective [problem]. Peer review forces perspective-taking [force resolution]. **Therefore:** structure peer review around specific criteria that make the evaluative lens explicit [solution]."

## Worked Example

**Scenario:** Design a pattern language for a pre-sessional EAP programme's first week — the critical period where students form their relationship with the programme.

```
SCOPE
Domain:        First week of a pre-sessional EAP programme
Scale range:   Programme identity (largest) → Individual session design (smallest)
Existing patterns: Orientation design literature, onboarding patterns from UX design
```

Three patterns from the language, at different scales:

```
PATTERN: Safe First Attempt
───────────────────────────
Context:       Students arrive with anxiety about their English level. The programme
               requires them to produce academic work. Follows from [Belonging Before
               Performance] (larger pattern).

Problem:       The first assessed task sets the emotional tone for the entire programme.
               If students fail or feel exposed on their first attempt, anxiety compounds
               and they disengage.

Forces:
  - Need to assess level accurately ←→ Need to avoid demoralising students
  - Authentic academic challenge ←→ Psychological safety for newcomers
  - Individual accountability ←→ Social support during transition

Therefore:     Design the first productive task as low-stakes, collaborative, and
               formative. Students work in pairs or small groups on a genuine academic
               task (not a trivial icebreaker), receive immediate supportive feedback
               (not grades), and see that the programme values their attempt, not just
               their accuracy. The task must be hard enough to be real but scaffolded
               enough that no student fails publicly.

Consequences:  Creates a context for [Visible Progress] (students need to see they
               are improving) and [Diagnostic Without Ranking] (the programme needs
               level data without creating a hierarchy). Students who feel safe on
               day one are more likely to take intellectual risks in week two.
```

```
PATTERN: Diagnostic Without Ranking
────────────────────────────────────
Context:       The programme needs to assess each student's level for grouping and
               teaching purposes. Follows from [Safe First Attempt].

Problem:       Traditional placement tests produce rankings that students experience
               as judgements of worth, not measures of current position. Students
               labelled "low" carry that identity all programme.

Forces:
  - Accurate assessment data ←→ Avoiding stigma
  - Differentiated grouping ←→ Student sense of belonging to a single cohort

Therefore:     Frame diagnostics as maps, not scores. Show each student their
               specific profile — strong in X, developing in Y — rather than a
               single rank or band. Use the language of "where you are now" and
               "where you're heading," never "how you compare." Share the profile
               with the student as a development tool, not as a gate.

Consequences:  Creates context for [Targeted Feedback] (tutors know specific
               strengths and gaps) and [Growth Narrative] (students track their
               development from a known starting point, not from a ranking).
```

## Boundaries

### This skill DOES:
- Identify recurring design problems and analyse their forces
- Write patterns in Alexandrian form
- Compose patterns into languages with scale hierarchy
- Guide generative design from large to small scale
- Create shared design vocabularies for teams

### This skill does NOT:
- Analyse organisational systems (use /systems-thinking)
- Make strategic choices (use /rumelt or /martin)
- Evaluate learning technologies (use /laurillard)
- Hunt for cognitive biases (use /kahneman)
