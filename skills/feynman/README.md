# /feynman — Feynman Thinking Framework

A Claude Code skill that applies Richard Feynman's meta-cognitive strategies as a structured thinking framework for working through ideas, problems, and decisions.

## What it does

When you describe something you want to think through, `/feynman` processes it through a seven-step procedure — Orient, Define, Decompose, Explain, Challenge, Reframe, Synthesize — drawing on ten Feynman-derived strategies to expose gaps in understanding, test assumptions, and generate clarity. It is a thinking partner, not a deliverable producer.

## Installation

Copy the `feynman` folder to your Claude Code skills directory:

```
~/.claude/skills/feynman/
    SKILL.md          # Skill definition and seven-step procedure
    principles.md     # Reference tables (strategies, profiles, question batteries, understanding levels)
    README.md         # This file
```

The skill is auto-discovered by Claude Code on startup. No other dependencies.

## Usage

```
/feynman [describe what you want to think through]
```

Or describe the problem naturally — the skill also triggers on phrases like "help me understand", "I'm not sure about", "what am I missing", "stress test this", "play devil's advocate", or "I'm stuck on".

## The seven steps

| Step | Name | What it does | Feynman Strategy |
|------|------|-------------|------------------|
| 0 | **Load** | Reads the principles reference file | — |
| 1 | **ORIENT** | Detects thinking task type, selects Quick or Deep mode, sets strategies | Configurator |
| 2 | **DEFINE** | States the idea plainly, separates claims from questions, flags jargon masking gaps | Feynman Algorithm + Names vs Knowledge |
| 3 | **DECOMPOSE** | Strips inherited assumptions, tests each premise, finds verified fundamentals | First Principles + Anti-Authority |
| 4 | **EXPLAIN** | Explains simply, exposes gaps, tests "could you build this?", rates understanding depth | Feynman Technique + Creation Test |
| 5 | **CHALLENGE** | Steel-mans objections, checks for self-deception, tests falsifiability | Intellectual Honesty + Questioning Assumptions |
| 6 | **REFRAME** | Generates 3+ genuinely different representations, follows surprising connections | Multiple Representations + Playful Curiosity |
| 7 | **SYNTHESIZE** | Refined understanding, honest gaps, connections to open questions, next moves | 12 Favorite Problems |

## Mode 1 vs Mode 2

| Mode | When | What you see |
|------|------|-------------|
| **Mode 1** (Quick) | Well-formed ideas, narrow scope, low stakes, idea clarification, creative exploration | ORIENT + DEFINE + EXPLAIN + SYNTHESIZE |
| **Mode 1** (Stuck) | User is blocked or going in circles | ORIENT + DEFINE + REFRAME + SYNTHESIZE |
| **Mode 2** (Deep) | Half-formed ideas, high stakes, stress-tests, assumption audits, problem diagnosis | All 7 steps with visible output blocks |

**Override:** Say "show all steps" to force Mode 2 on any task. Say "just help me unstick" to force Stuck mode.

## The ten strategies

1. **Feynman Technique** — Explain simply to expose gaps in understanding
2. **First Principles** — Strip to fundamentals, rebuild from verified foundations
3. **Creation Test** — "What I cannot create, I do not understand"
4. **Intellectual Honesty** — "You must not fool yourself — and you are the easiest person to fool"
5. **Playful Curiosity** — Follow genuine interest; curiosity signals where real learning is
6. **Multiple Representations** — See from different angles; each framing reveals what others hide
7. **Questioning Assumptions** — Test every premise, especially the "obvious" ones
8. **12 Favorite Problems** — Maintain open questions; test every idea against all of them
9. **Names vs Knowledge** — Labels are not explanations; demand mechanisms
10. **Anti-Authority** — Judge ideas on merit, not source

## Understanding levels

Used during EXPLAIN to rate depth of understanding:

| Level | Name | You can... |
|-------|------|-----------|
| 1 | Surface | Name it and recognise it |
| 2 | Structural | Describe how it connects to other concepts |
| 3 | Mechanistic | Explain how it works — process, causation, dynamics |
| 4 | Generative | Create new instances, predict novel behaviour, teach it |

## Thinking task types

- **Idea clarification** — fuzzy intuition → clear proposition
- **Problem diagnosis** — known failure → identified cause
- **Decision analysis** — choice between options → clear criteria and recommendation
- **Assumption audit** — accepted belief → tested premises
- **Understanding deepening** — label-recognition → mechanistic understanding
- **Proposal stress-test** — draft proposal → adversarially tested position
- **Creative exploration** — constrained thinking → new possibilities
- **Stuck / blocked** — impasse → new angle and movement

## Example invocations

**Idea clarification:**
```
/feynman I have an idea about using peer observation to improve teaching quality but I'm not sure it actually works
```

**Understanding deepening:**
```
/feynman Everyone keeps talking about decolonising the curriculum but I don't think most people can explain what they actually mean by it
```

**Stuck/blocked:**
```
/feynman I'm stuck on how to write this committee paper about assessment reform
```

**Proposal stress-test:**
```
/feynman Stress test this: we should move all summative assessment to portfolio-based
```

## Files

| File | Purpose |
|------|---------|
| `SKILL.md` | Skill frontmatter, theoretical foundation, seven-step procedure (Steps 0-7), Mode 1 condensed procedure, interaction patterns, architecture diagram |
| `principles.md` | Ten strategy definitions with tests and failure modes, configurator profiles for 8 thinking task types, question batteries for each step, representation space vocabulary, understanding levels, 12 Favorite Problems template |

## Requirements

- Claude Code CLI
- No other dependencies. No Python scripts, no npm packages. The skill is pure prompt engineering — Claude performs the reasoning directly.