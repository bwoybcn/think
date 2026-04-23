---
name: jobs-to-be-done
description: Apply Clayton Christensen's Jobs-to-be-Done framework to understand what users hire products, services, or courses to do. Triggers on "what job does this do", "jobs to be done", "what are users hiring this for", "struggling moment", "why do people choose", "forces of progress", "non-consumption", "what job is this course doing", "hiring and firing", "JTBD", or when the user invokes /jobs-to-be-done directly. For understanding demand-side causality in adoption and innovation, not for competitive strategy (use /rumelt or /martin).
user-invocable: true
argument-hint: <product, service, course, or offering to analyse through the jobs lens>
allowed-tools: Read, Write, WebSearch, WebFetch
---

# Jobs-to-be-Done

Apply Clayton Christensen's Jobs-to-be-Done framework to understand why people adopt, abandon, or ignore things — and how to design things they will actually hire. "People don't want a quarter-inch drill. They want a quarter-inch hole."

The framework shifts the unit of analysis from the customer to the *job*: the progress a person is trying to make in a particular circumstance. The same person has different jobs at different times. Demographics do not predict jobs. Circumstances do.

Based on Christensen's *Competing Against Luck* (2016), *The Innovator's Solution* (2003), and the Moesta/Spiek Switch interview methodology. Education application draws on Horn & Moesta's *Choosing College* (2019).

## Core Orientation

- **People hire solutions to make progress.** A student does not "buy" an EAP course — they hire it to do a job. The job might be "help me survive my first semester" or "prove to my family I can do this." The course is the employee. If it does the job, it gets rehired. If it does not, it gets fired.
- **The job is defined by the circumstance, not the customer.** The same student has different jobs in different moments. Monday morning (overwhelmed, needs structure) versus Thursday evening (curious, wants to explore). Different jobs, different designs.
- **Every job has three dimensions.** Functional (the practical task), emotional (how I want to feel), and social (how I want to be perceived). Most designers overindex on functional and underweight emotional and social — which are often the real hiring criteria.
- **Struggling moments create demand.** People do not shop for solutions when things are going well. They hire when they struggle. Find the struggle, and you find the job.

## Arguments

- `$ARGUMENTS` — A product, service, course, programme, tool, or offering to analyse. Can also be a question about why users are adopting, abandoning, or not using something. If no arguments are provided, ask the user what they want to understand through the jobs lens.

## Procedure

### Step 1: STRUGGLE — Find the Triggering Moment

**1a. Identify the struggling moment.** When and where do people experience friction, frustration, or a gap between their current situation and desired progress? What are the workarounds they use? What complaints recur?

**1b. Look for non-consumption.** Who has this job but is hiring *nothing*? What prevents them from making progress? Non-consumption is often the richest territory — it reveals unserved jobs.

**1c. Listen for the language of struggle.** "I can't figure out how to...", "It takes too long to...", "I wish I could...", "Every time I try to...", "Nobody seems to offer..."

```
STRUGGLE
Struggling moments:
  1. [when/where people hit friction] — frequency: [how often this occurs]
  2. [another struggling moment]
Non-consumption:   [who has the job but is hiring nothing — and why]
Workarounds:       [what makeshift solutions people use in the absence of a good hire]
```

### Step 2: FRAME — Articulate the Job

**2a. Write the job story.** Use the format:

**"When I [situation/circumstance], I want to [motivation], so I can [expected outcome]."**

**2b. Test the level of abstraction:**
- Too narrow = a feature or task: "create a bibliography" (this is a task, not a job)
- Too broad = a universal need: "succeed in life" (not actionable)
- Right level = a complete unit of progress: "organise and present my research sources to demonstrate I have engaged with the literature"

**2c. Keep it solution-agnostic.** The job must NOT name a specific solution. "Use Turnitin to check my essay" is not a job. "Verify my work meets academic integrity standards before submitting" is.

**2d. Check stability.** Jobs are stable over time — solutions change. Students have always needed to "prove I can think critically in my discipline." The tools they hire to do that job have changed (from handwritten exams to digital portfolios), but the job has not.

```
FRAME
Job story:         "When I [situation], I want to [motivation], so I can [outcome]"
Level check:       [too narrow / right level / too broad]
Solution-agnostic: [yes / no — does it name a specific solution?]
Stable over time:  [yes / no — would this job exist 10 years ago? 10 years from now?]
```

### Step 3: DIMENSIONS — Map Functional, Emotional, Social

**3a. Functional dimension.** The practical task or outcome. What do they need to get *done*?

**3b. Emotional dimension.** How do they want to *feel*? Confident? Safe? In control? Not stupid? Not left behind? This is often the dominant dimension — people fire solutions that make them feel inadequate even if the functional outcome is good.

**3c. Social dimension.** How do they want to be *perceived*? Competent? Responsible? Modern? A good parent? A serious professional? Social jobs drive adoption (and abandonment) more than most designers realise.

```
DIMENSIONS
Functional:  [what they need to get done]
Emotional:   [how they want to feel — and how they DON'T want to feel]
Social:      [how they want to be perceived — and by whom]
Dominant:    [which dimension is actually driving the hire — often not functional]
```

### Step 4: FORCES — Map the Progress Dynamics

When someone considers switching from a current solution to a new one, four forces operate simultaneously:

**Compelling change:**
1. **Push of the current situation** — dissatisfaction, pain, frustration with the status quo
2. **Pull of the new solution** — attraction, imagined better future, magnetism

**Opposing change:**
3. **Anxiety of the new** — uncertainty, fear, "what if it doesn't work?", learning curve
4. **Inertia of the current** — comfort of the familiar, switching costs, "the devil you know"

A person switches only when **Push + Pull > Anxiety + Inertia**.

This explains why superior solutions often fail: they have strong pull but ignore anxiety and inertia. Reducing anxiety (free trials, scaffolding, social proof) and overcoming inertia (making switching effortless) are as important as increasing pull.

```
FORCES
Push (away from current):    [what frustration drives change]
Pull (toward new):           [what attracts them to the new solution]
Anxiety (of new):            [what fears hold them back]
Inertia (of current):       [what habits and switching costs keep them in place]

Balance:    Push + Pull [> / < / ≈] Anxiety + Inertia
Design implication: [what to reduce/increase to tip the balance]
```

### Step 5: COMPETE — Identify the Real Competition

**5a. What are they hiring now?** The real competition is not other products in your category. It is whatever the person currently hires to do the job — including "nothing" (non-consumption) and surprising alternatives from completely different categories.

The morning milkshake's competition was not other milkshakes. It was bananas, bagels, doughnuts, and boredom.

**5b. What did they fire?** Understanding what was fired reveals what was inadequate about the previous solution — and what the new hire must do better.

```
COMPETE
Currently hired:   [what solution(s) are people using for this job now]
Recently fired:    [what they stopped using, and why]
Surprising competitors: [alternatives from outside the obvious category]
Why the current hire is inadequate: [what struggling moment persists despite the current solution]
```

### Step 6: DESIGN — Design for the Job

Based on the analysis, specify what a solution must do to get hired:

**6a. Must-haves.** What functional, emotional, and social requirements are non-negotiable? If missing, the solution will not get hired regardless of other qualities.

**6b. Anxiety reducers.** What specific design choices reduce adoption anxiety? (Scaffolding, guarantees, familiar patterns, social proof, easy reversibility.)

**6c. Inertia breakers.** What makes switching from the current solution effortless? (Low setup cost, migration support, immediate visible value.)

```
DESIGN FOR THE JOB
Must-haves:
  Functional: [what it must do]
  Emotional:  [how it must make them feel]
  Social:     [how it must make them appear]

Anxiety reducers:   [specific design choices]
Inertia breakers:   [specific design choices]
Success metric:     [how to know the job is being done — from the user's perspective, not yours]
```

## Interaction Patterns

### "What job is this course doing?"
Full procedure: STRUGGLE → FRAME → DIMENSIONS → FORCES → COMPETE → DESIGN. In an education context, the five jobs from *Choosing College* are useful reference frames: "get into the best school", "do what's expected", "get away", "step it up", "extend myself."

### "Why are students dropping out?"
Focus on FORCES (Step 4). What anxiety and inertia are students experiencing? What push is insufficient? Students don't drop out because the programme is bad — they fire it because it stopped doing the job they hired it for.

### "Why won't people adopt this tool?"
Focus on FORCES and COMPETE. The tool may have strong pull but is failing to address anxiety (learning curve, fear of change) or inertia (existing workflows, switching costs). Design for anxiety reduction and inertia-breaking, not just features.

### "What's the difference from personas?"
Personas describe who the customer IS (demographics, psychographics). Jobs describe what the customer is trying to DO (progress in a circumstance). The same persona can have different jobs at different times. Jobs predict behaviour; personas describe populations.

## Worked Example

**Scenario:** An EAP centre is redesigning its pre-sessional programme and wants to understand what students are actually hiring it to do.

```
STRUGGLE
Struggling moments:
  1. Students arrive unable to follow lectures in their discipline — they understand
     individual words but can't construct meaning at lecture speed. Daily frustration.
  2. Students receive first essay feedback and are shocked by low marks — they wrote
     what felt like a good essay in their previous educational context.
  3. Students feel isolated — they can't participate in seminar discussions quickly
     enough and retreat into silence.
Non-consumption:   Students who need pre-sessional support but skip it, planning to
                   "figure it out when they arrive." They underestimate the gap.
Workarounds:       Recording lectures and replaying at half speed. Asking coursemates
                   for notes. Using L1 translation apps during seminars.
```

```
FRAME
Job story:         "When I arrive in the UK to start my postgraduate degree and
                    realise I cannot follow my lectures or write what my tutors expect,
                    I want to rapidly close the gap between my current academic English
                    and what my discipline requires, so I can participate fully and
                    succeed from week one of my degree."
Level check:       Right level — specific enough to design for, broad enough to be stable
```

```
DIMENSIONS
Functional:  Close the academic English gap — lecture comprehension, essay writing,
             seminar participation, discipline-specific conventions
Emotional:   "I don't want to feel stupid in front of my classmates." "I want to
             feel like I belong in this university, not like an imposter."
Social:      "I want my tutors to see me as a capable scholar, not a 'language student.'"
             "I want my family to know their investment was worth it."
Dominant:    Emotional and social — students who feel they belong persist even when
             the functional gap is large. Students who feel humiliated leave even
             when their English is adequate.
```

```
FORCES
Push:        Can't follow lectures; essay marks are low; silence in seminars
Pull:        Promise of fluency, confidence, academic success, belonging
Anxiety:     "What if the pre-sessional just delays the same failure?"
             "What if I'm the worst in the class?" "What if it stigmatises me?"
Inertia:     Cost (financial + time), leaving home earlier, unfamiliarity

Balance:     Push + Pull currently > Anxiety + Inertia for students who enrol.
             But Anxiety + Inertia wins for non-consumers — those who skip it.
Design:      Reduce anxiety: day-one diagnostic that shows specific gaps (not a
             ranking). Visible weekly progress metrics. Normalise the gap.
             Break inertia: online pre-arrival module that builds familiarity
             before physical arrival.
```
