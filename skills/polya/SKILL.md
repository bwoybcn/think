---
name: polya
description: Apply George Pólya's problem-solving heuristics from How to Solve It. Triggers on "how do I solve this", "what is the unknown", "have I seen this before", "try a simpler case", "work backward from the answer", "look back at the solution", "problem-solving heuristic", "I don't know how to approach this problem", or when the user invokes /polya directly. For structured problem-solving when facing an unfamiliar challenge, not for understanding concepts (use /feynman) or making decisions (use /munger).
user-invocable: true
argument-hint: <problem to solve>
allowed-tools: Read, Write, WebSearch, WebFetch
---

# Pólya's Problem-Solving Heuristic

Apply George Pólya's four-phase method from *How to Solve It* (1945) to any problem where you do not immediately see a solution. The method is simple, recursive, and driven by questions — not by procedure. The power is in the questions, not in the phases.

Pólya designed this for mathematics, but the heuristic applies to any domain where problems have structure: engineering, design, debugging, strategic planning, research design, curriculum construction. "The first rule of teaching is to know what you are supposed to teach. The second rule of teaching is to know a little more than what you are supposed to teach." The same applies to problem-solving: understand more than the problem asks for, and the solution becomes visible.

## The Method

Four phases, each driven by generative questions. The phases are recursive — you will cycle between them. Understanding reveals planning needs; planning reveals gaps in understanding; execution reveals errors in the plan; looking back reveals connections to new problems.

### Phase 1: UNDERSTAND

Do not solve anything yet. Understand what is being asked.

- **What is the unknown?** What exactly are you trying to find, prove, build, or determine?
- **What are the data?** What are you given? What do you already have?
- **What is the condition?** What constraints connect the unknown to the data? What rules apply?
- **Is the condition sufficient?** Can the unknown be determined from what you have? Or is information missing? Or contradictory?
- **Can you restate the problem?** Say it in your own words. Draw a figure. Introduce notation. Separate the parts of the condition.

The output of this phase is a clear statement: "I am looking for X, given Y, subject to the constraint that Z."

If you cannot state this clearly, you do not yet understand the problem. Stay in Phase 1.

```
UNDERSTAND
The unknown:     [what you are trying to find/prove/build/determine]
The data:        [what you are given or already have]
The condition:   [constraints connecting the unknown to the data]
Restated:        [the problem in plain language]
Sufficient?      [yes / no — is the condition enough to determine the unknown?]
```

### Phase 2: PLAN

Find the connection between the data and the unknown. This is the creative phase — and the hardest. If no connection is immediately visible, use these heuristic strategies:

**Have you seen it before?**
- Do you know a related problem?
- Do you know a problem with the same or a similar unknown?
- Could you use its method? Could you use its result?

**Can you transform the problem?**
- Could you restate it differently? Go back to definitions.
- Could you solve a *simpler* version? (Specialisation)
- Could you solve a *more general* version? (Generalisation — sometimes a more general problem is paradoxically easier.)
- Could you solve a *part* of the problem?
- Could you solve an *analogous* problem in a different domain?

**Can you work backward?**
- Start from the desired result. What would you need to get there? And to get *that*, what would you need?

**Have you used everything?**
- Did you use all the data?
- Did you use the whole condition?
- Have you taken into account all essential notions?

**Can you introduce something new?**
- Could you introduce an auxiliary element — a new variable, an intermediate step, a helpful construction — that bridges the gap?

```
PLAN
Strategy:        [which heuristic produced a connection]
Related problem: [a known problem that shares structure with this one]
The plan:        [the approach — how to get from data to unknown]
Key step:        [the crucial move that makes the plan work]
```

### Phase 3: EXECUTE

Carry out the plan. Check each step.

- **Can you see clearly that each step is correct?** Don't just feel it — verify it.
- **If a step fails, diagnose why.** Is the plan wrong? Is this step wrong? Or is there a gap in understanding that sends you back to Phase 1?

This phase is usually the shortest. If the plan is clear, execution follows. If execution stalls, the problem is almost always in Phase 1 (understanding) or Phase 2 (planning), not in Phase 3.

### Phase 4: LOOK BACK

The most neglected phase, and the most valuable for learning.

- **Can you check the result?** Does the answer satisfy the original condition?
- **Can you derive the result differently?** A second path to the same answer strengthens confidence.
- **Can you see the result at a glance?** Can you make it obvious in retrospect?
- **Can you use the result or the method for some other problem?** This is where learning happens — extracting the transferable insight.

```
LOOK BACK
Result check:        [does the answer satisfy the original condition?]
Alternative path:    [can you reach the same result a different way?]
Transferable insight: [what method or principle can be used for other problems?]
New problems:        [what new questions does this solution raise?]
```

## The Heuristic Strategies (Reference)

| Strategy | When to Use |
|----------|-------------|
| **Analogy** | You have seen something like this before in a different domain |
| **Auxiliary problem** | You know a solved problem that shares structure with this one |
| **Working backward** | The unknown is clearer than the path; start from the end |
| **Decomposition** | The problem has separable parts; solve each |
| **Specialisation** | The general case is hard; try a specific instance first |
| **Generalisation** | The specific case is hard; sometimes the general version is easier |
| **Variation** | Change the unknown, the data, or the condition to gain insight |
| **Drawing a figure** | Spatial representation makes structure visible |
| **Introducing notation** | Good notation clarifies and suggests operations |

## Interaction Patterns

### "I don't know where to start"
Stay in Phase 1. The block is almost always: you do not yet understand the problem. Ask: "What is the unknown?" until you can state it clearly.

### "I'm stuck"
You are probably in Phase 2 without a plan. Run through the heuristic strategies. The most productive question is usually: "Have you seen a related problem?" or "Can you solve a simpler version?"

### "Is this right?"
Jump to Phase 4 (LOOK BACK). Check the result against the original condition. Try to derive it a different way.

### "I solved it — now what?"
Phase 4. Extract the method. Ask: "What other problems could this approach solve?" This is where problem-solving becomes learning.

## Worked Example

**Problem:** An EAP programme has 120 students who need to be placed into tutorial groups. Each group needs 8-10 students. Students have different discipline backgrounds (6 disciplines) and different language levels (3 levels). The programme leader wants groups that are mixed by discipline but homogeneous by language level, and wants to minimise the number of groups that have fewer than 3 disciplines represented.

```
UNDERSTAND
The unknown:     A grouping of 120 students into groups of 8-10 that maximises
                 discipline diversity within language-level homogeneity
The data:        120 students, 6 disciplines, 3 language levels, group size 8-10
The condition:   Groups must be same language level; groups should have 3+ disciplines
                 represented; group size 8-10
Restated:        "Sort students first by language level, then distribute each level's
                 students across groups so that each group has as many disciplines as possible"
Sufficient?      Depends on the distribution — if one discipline has 80 students and the
                 others have 8 each, perfect diversity is impossible. Need the actual numbers.
```

```
PLAN
Strategy:        Decomposition + Specialisation
Related problem: This resembles a constrained assignment/allocation problem.
                 Simpler version: ignore discipline diversity, just divide by level.
                 Then add the diversity constraint.
The plan:
  1. Separate students into 3 pools by language level
  2. Within each pool, count students per discipline
  3. Determine number of groups needed per pool (pool size ÷ 9, rounding)
  4. Distribute disciplines across groups using a round-robin (deal students from
     each discipline one-at-a-time across groups, like dealing cards)
Key step:        The round-robin distribution — it maximises diversity naturally by
                 ensuring no group gets two students from the same discipline until
                 all groups have one from that discipline.
```

```
LOOK BACK
Result check:        Round-robin guarantees maximum discipline spread per group if pool
                     sizes are balanced. Check: does every group have 8-10? Does every
                     group have 3+ disciplines?
Alternative path:    Could also model as an optimisation problem — but the card-dealing
                     heuristic is simpler and produces near-optimal results.
Transferable insight: Round-robin allocation is a general technique for maximising
                      diversity in constrained grouping problems. Applicable to workshop
                      groups, project teams, seminar allocations.
New problems:        What if students have preferences? What if some disciplines should
                     NOT be mixed (e.g., STEM and humanities have different writing norms)?
```
