---
name: think
description: Route to the right thinking framework for your situation. Triggers on "help me think about", "which framework", "what thinking tool", "how should I approach", "think with me", "thinking mode", "which thinker", or when the user invokes /think directly. This is the entry point to 14 structured thinking skills — describe your situation and get routed to the right framework or a recommended sequence.
user-invocable: true
argument-hint: <your situation, challenge, or question — describe what you're facing>
allowed-tools: Read, Write, WebSearch, WebFetch
---

# Think — Structured Thinking Router

You have access to 14 structured thinking frameworks, each modelled on a specific thinker's operationalisable system. This skill helps you find the right one — or the right sequence — for what you're actually facing.

Describe your situation. I'll recommend a framework and explain why, or chain several if the problem spans modes.

## The Thinking Modes

### Understand — "I need to get my head around something"

| Skill | Thinker | Use when... |
|-------|---------|------------|
| `/feynman` | Richard Feynman | You need to understand something deeply — explain it simply, find gaps, test whether you really get it |
| `/polya` | George Pólya | You face an unfamiliar problem and don't know where to start — structured heuristic questions to find a path |

### Judge — "I need to make a decision or avoid a mistake"

| Skill | Thinker | Use when... |
|-------|---------|------------|
| `/munger` | Charlie Munger | High-stakes judgement call — inversion, multi-model scan, lollapalooza check. Avoiding stupidity over seeking brilliance |
| `/kahneman` | Daniel Kahneman | You suspect your reasoning is biased — systematic bias audit, reference-class forecasting, decision hygiene |
| `/klein` | Gary Klein | Decision under time pressure with relevant expertise — situation assessment, mental simulation, premortem |

**Kahneman vs Klein:** Kahneman asks "where might I be wrong?" Klein asks "what is this situation telling me?" Use Kahneman when you distrust your intuition. Use Klein when you trust your expertise but want to stress-test a plan. The expertise audit determines which stance fits your domain.

### Strategise — "I need to set direction or diagnose why things aren't working"

| Skill | Thinker | Use when... |
|-------|---------|------------|
| `/rumelt` | Richard Rumelt | Evaluating or building strategy — bad strategy detection, finding the crux, building the kernel |
| `/martin` | Roger Martin | Resolving either/or tensions, structuring strategic choices — integrative thinking, choice cascade, WWHTBT |
| `/systems-thinking` | Donella Meadows | A complex situation where fixes keep failing — map feedback loops, find leverage points, identify system traps |

**Rumelt → Martin:** Use Rumelt first to diagnose the challenge and find the crux. Then Martin to structure the choices that respond to it and resolve trade-offs.

### Design — "I need to build something for users or learners"

| Skill | Thinker | Use when... |
|-------|---------|------------|
| `/backward-design` | Wiggins & McTighe | Designing a course, unit, or assessment — start from understanding goals, design evidence, then plan experiences |
| `/laurillard` | Diana Laurillard | Evaluating a learning technology or auditing a course design — does it support genuine learning or just deliver content? |
| `/jobs-to-be-done` | Clayton Christensen | Understanding what users hire a product/service/course to do — struggling moments, forces of progress, non-consumption |
| `/alexander-patterns` | Christopher Alexander | Creating a design vocabulary from recurring problems — pattern identification, force analysis, language composition |

**Backward-design → Laurillard:** Use backward design to establish WHAT students should understand and HOW to assess it. Then Laurillard to evaluate WHETHER the planned learning activities actually produce that understanding.

### Test — "I need to evaluate whether a claim holds up"

| Skill | Thinker | Use when... |
|-------|---------|------------|
| `/popper` | Karl Popper | Testing whether a claim is falsifiable, designing severe tests, evaluating evidence — conjectures and refutations |

### Communicate — "I need to make my writing clear"

| Skill | Thinker | Use when... |
|-------|---------|------------|
| `/williams-style` | Joseph Williams | Editing prose for clarity — characters and actions, nominalization diagnosis, given/new contract, cohesion |

## Procedure

### Step 1: Listen and Classify

When the user describes their situation, classify it into one or more thinking modes:

| Signal | Mode | Primary skill |
|--------|------|--------------|
| "I don't understand...", "help me think through...", "what does X actually mean?" | Understand | `/feynman` |
| "I don't know how to solve...", "where do I start?", "I'm stuck on a problem" | Understand | `/polya` |
| "Should I...", "Is this a good idea?", "What could go wrong?" | Judge | `/munger` |
| "Am I biased?", "What's the outside view?", "Check my forecast" | Judge | `/kahneman` |
| "Trust my gut?", "What's this situation telling me?", "Run a premortem" | Judge | `/klein` |
| "Is this good strategy?", "What's our real challenge?", "Why isn't this working?" | Strategise | `/rumelt` |
| "X or Y?", "False dichotomy?", "Where to play?" | Strategise | `/martin` |
| "Why does this keep happening?", "Feedback loops", "Unintended consequences" | Strategise | `/systems-thinking` |
| "Design this course", "What should students understand?" | Design | `/backward-design` |
| "Does this tool support learning?", "Is this just lectures?" | Design | `/laurillard` |
| "What job does this do?", "Why are people choosing/leaving?" | Design | `/jobs-to-be-done` |
| "Recurring design problem", "Build a design vocabulary" | Design | `/alexander-patterns` |
| "Is this testable?", "What would prove this wrong?" | Test | `/popper` |
| "Make this clearer", "Why does this sound academic?" | Communicate | `/williams-style` |

### Step 2: Recommend

**Single framework:** If the situation maps clearly to one skill, recommend it with a one-line explanation of why, then ask if the user wants to invoke it.

**Sequence:** If the situation spans modes, recommend a sequence. Common sequences:

| Situation | Sequence |
|-----------|----------|
| "Evaluate and fix our strategy" | `/rumelt` (diagnose) → `/martin` (choose) → `/systems-thinking` (if systemic) |
| "Design a new course" | `/jobs-to-be-done` (what job?) → `/backward-design` (design curriculum) → `/laurillard` (evaluate activities) |
| "Should we adopt this technology?" | `/kahneman` (bias check on the decision) → `/laurillard` (does it support learning?) → `/popper` (are the vendor claims testable?) |
| "I have a proposal to stress-test" | `/feynman` (do I understand it?) → `/popper` (are the claims testable?) → `/munger` (invert — how could it fail?) |
| "Make a high-stakes decision" | `/kahneman` (bias audit) → `/klein` (premortem) → `/munger` (inversion + margin of safety) |
| "I need to write something clearly about a complex topic" | `/feynman` (understand it first) → `/williams-style` (edit the draft) |
| "Solve an unfamiliar problem" | `/polya` (heuristic problem-solving) → `/feynman` (deepen understanding of the solution) |

### Step 3: Invoke or Explain

If the user agrees with the recommendation, invoke the skill directly. If they want to understand the options better, explain the relevant frameworks briefly and let them choose.

## Interaction Patterns

### "Which framework should I use?"
Run the classification. Recommend with reasoning.

### "Use all of them"
That's almost never productive. Ask what the actual goal is, then recommend the 2-3 that matter most.

### "What's the difference between X and Y?"
Explain the specific distinction. The most common confusions:
- **Feynman vs Popper**: Feynman tests understanding; Popper tests claims
- **Kahneman vs Klein**: Kahneman distrusts intuition; Klein respects it. The expertise audit bridges them.
- **Kahneman vs Munger**: Kahneman catalogues biases descriptively; Munger builds practical checklists and structures
- **Rumelt vs Martin**: Rumelt diagnoses challenges; Martin resolves choices
- **Backward-design vs Laurillard**: Backward design sets goals and assessments; Laurillard evaluates activities and technologies
- **Pólya vs Feynman**: Pólya solves problems you don't yet know how to solve; Feynman deepens understanding of things you partly grasp

### "Just pick one"
Pick the one that best matches the user's actual situation. Err toward the simplest appropriate framework. Don't over-prescribe.

### "Tell me about all of them"
Brief overview of the 14 skills organised by mode (the table above). Keep it scannable — the user can dig into any skill they want.
