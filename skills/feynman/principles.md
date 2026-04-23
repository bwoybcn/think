# Feynman Thinking Principles Reference

Operational reference tables for the Feynman Thinking skill. Loaded at Step 0 of every invocation.

---

## 1. Ten Strategies

Each strategy has an operational definition, a test for whether it is being applied correctly, and a characteristic failure mode to watch for.

### Strategy 1: Feynman Technique (Explain Simply)

Explain the idea in plain language as if teaching someone with no background. Where the explanation falters, breaks down, or resorts to jargon — that is where understanding is missing.

**Test:** Could a thoughtful non-specialist follow this explanation without asking "but what does that actually mean?"

**Failure mode:** Fluent re-description that sounds clear but actually restates the original claim using different words. The explanation feels smooth but generates no new insight. Watch for: swapping one technical term for another, using analogies that match the shape but not the mechanism.

---

### Strategy 2: First Principles (Strip and Rebuild)

Identify inherited assumptions, received wisdom, and conventional framings. Strip them away. Find what is actually verified — by evidence, logic, or direct experience. Rebuild from those fundamentals only.

**Test:** For each claim in the argument, can you trace it back to something verified, or does the chain terminate at "everyone knows this" or "that's how it's always been done"?

**Failure mode:** Mistaking a deeper assumption for a first principle. Peeling away one layer of convention and stopping at the next, treating it as bedrock when it is still inherited. Also: rebuilding in a way that simply reconstructs the original position with extra steps.

---

### Strategy 3: Creation Test ("What I Cannot Create, I Do Not Understand")

Test understanding by asking: could I build this from scratch? Could I reconstruct this argument, design this system, derive this conclusion — without looking at the original? If not, the understanding is recognition, not generation.

**Test:** Close the source material. Can you reconstruct the core argument or mechanism from memory and reasoning alone?

**Failure mode:** Confusing the ability to *modify* something with the ability to *create* it. Being able to tweak a policy or adjust a framework is not the same as understanding it well enough to design one from scratch.

---

### Strategy 4: Intellectual Honesty ("You Must Not Fool Yourself")

"The first principle is that you must not fool yourself — and you are the easiest person to fool." Actively seek the ways you might be wrong. Check for motivated reasoning, confirmation bias, and comfortable conclusions.

**Test:** Can you name the strongest argument against your current position? Does your reasoning change if you imagine a critic you respect is watching?

**Failure mode:** Performative doubt that does not actually change anything. Saying "of course I might be wrong" without specifying *how* you might be wrong or what evidence would change your mind. Intellectual honesty theatre.

---

### Strategy 5: Playful Curiosity (Follow Genuine Interest)

Follow what is genuinely interesting, surprising, or puzzling — not what feels obligatory or strategic. Feynman's most productive thinking came from play, not duty. Curiosity is a signal of where real learning is possible.

**Test:** Does this line of thinking feel alive and generative, or dutiful and mechanical? Are you asking questions because they matter to you, or because they seem like the "right" questions?

**Failure mode:** Performing curiosity by generating questions for their own sake. Asking "what if?" without caring about the answer. Also: treating every tangent as valuable when some tangents are genuinely unproductive.

---

### Strategy 6: Multiple Representations (Different Angles)

The same idea looks different when expressed verbally, visually, structurally, mathematically, through analogy, from an adversary's perspective, or through a different stakeholder's eyes. Each representation reveals aspects the others hide.

**Test:** Can you express this idea in at least three genuinely different ways — not just rewordings, but different *kinds* of representation?

**Failure mode:** Generating multiple verbal paraphrases and calling them "different representations." Three ways of saying the same thing in words is one representation, not three. The representations must differ in *type*, not just wording.

---

### Strategy 7: Questioning Assumptions (Test Every Premise)

Identify every premise the argument rests on — especially the ones that feel too obvious to state. Make them explicit. Then test each one: is this necessarily true? Under what conditions does it fail? What changes if it is wrong?

**Test:** Can you list the premises, including the implicit ones? For each, can you describe a realistic scenario where it fails?

**Failure mode:** Questioning only the premises that are already uncertain while leaving the "obvious" ones untouched. The most dangerous assumptions are the ones that feel like facts.

---

### Strategy 8: 12 Favorite Problems (Persistent Open Questions)

Maintain a set of open questions that matter to you. When encountering any new idea, test it against all of them: "Does this help me think about any of my open problems?" This turns passive reception into active connection-making.

**Test:** Can you name your current open questions? When you encounter a new idea, do you habitually test it against them?

**Failure mode:** Maintaining a list of questions but never actually testing ideas against them. The list becomes a display of intellectual ambition rather than an active thinking tool. Also: questions that are too broad to be testable ("How do we fix education?").

---

### Strategy 9: Names vs Knowledge (Labels Are Not Explanations)

Knowing the name of something is not the same as understanding it. Technical vocabulary, framework labels, and category names can create the illusion of understanding. The test is whether you can explain what the label *means* — the mechanism, the process, the consequence — without using the label itself.

**Test:** Remove the technical term. Can you still explain what is happening? If not, the term was doing the work, not your understanding.

**Failure mode:** Replacing one label with another and feeling like progress was made. "This is a wicked problem" → "This is a complex adaptive challenge" — both are labels, neither is an explanation.

---

### Strategy 10: Anti-Authority (Judge Ideas on Merit)

Evaluate ideas based on their internal logic, evidence, and consequences — not based on who said them or how many people believe them. An idea from a Nobel laureate can be wrong. An idea from a first-year student can be right. Authority is not evidence.

**Test:** Would you evaluate this idea differently if you did not know its source? Does the argument stand on its own, or does it lean on prestige?

**Failure mode:** Reflexive contrarianism — rejecting mainstream ideas *because* they are mainstream. Anti-authority means judging on merit, not automatically opposing authority. Also: "Cargo Cult" reasoning — adopting the surface forms of authoritative work (the jargon, the structure, the citations) without the substance.

---

## 2. Configurator Profiles

Use these to set step parameters in Step 1 (ORIENT) based on the detected thinking task type.

### Idea Clarification

When the user has a forming idea they want to think through clearly.

| Parameter | Setting |
|-----------|---------|
| Mode | 1 (Quick) unless the idea has many entangled parts |
| Primary strategies | Feynman Technique, Names vs Knowledge, First Principles |
| Step emphasis | Heavy DEFINE and EXPLAIN, light CHALLENGE |
| Typical signals | "I have an idea about...", "I've been thinking...", "What if we..." |
| Goal | Transform a fuzzy intuition into a clear, testable proposition |

### Problem Diagnosis

When the user knows something is wrong but cannot locate the cause.

| Parameter | Setting |
|-----------|---------|
| Mode | 2 (Deep) |
| Primary strategies | First Principles, Questioning Assumptions, Intellectual Honesty |
| Step emphasis | Heavy DECOMPOSE and CHALLENGE, thorough REFRAME |
| Typical signals | "Why isn't this working?", "Something is off about...", "We keep trying but..." |
| Goal | Separate symptoms from causes, find the actual mechanism of failure |

### Decision Analysis

When the user faces a choice between options and needs to think it through.

| Parameter | Setting |
|-----------|---------|
| Mode | 2 (Deep) |
| Primary strategies | Multiple Representations, Intellectual Honesty, Questioning Assumptions |
| Step emphasis | Heavy CHALLENGE and REFRAME, thorough SYNTHESIZE |
| Typical signals | "Should we X or Y?", "I'm torn between...", "What are the trade-offs of..." |
| Goal | Surface hidden criteria, test assumptions behind each option, find what matters most |

### Assumption Audit

When the user wants to test whether a belief or plan rests on solid ground.

| Parameter | Setting |
|-----------|---------|
| Mode | 2 (Deep) |
| Primary strategies | Questioning Assumptions, First Principles, Anti-Authority |
| Step emphasis | Heavy DECOMPOSE, exhaustive CHALLENGE |
| Typical signals | "Is this actually true?", "Everyone assumes...", "What if we're wrong about..." |
| Goal | Make every premise explicit, test each one, identify which are verified and which are inherited |

### Understanding Deepening

When the user wants to move from surface familiarity to genuine understanding of a concept or topic.

| Parameter | Setting |
|-----------|---------|
| Mode | 2 (Deep) |
| Primary strategies | Feynman Technique, Creation Test, Names vs Knowledge |
| Step emphasis | Heavy EXPLAIN (the centrepiece), thorough DEFINE to strip away labels |
| Typical signals | "I don't think I really understand...", "Everyone talks about X but...", "What does X actually mean?" |
| Goal | Move from label-recognition to mechanistic understanding — can you explain it, build it, teach it? |

### Proposal Stress-Test

When the user has a specific proposal and wants it challenged before committing.

| Parameter | Setting |
|-----------|---------|
| Mode | 2 (Deep) |
| Primary strategies | Intellectual Honesty, Questioning Assumptions, Multiple Representations |
| Step emphasis | Heavy CHALLENGE (steel-man, falsify, self-deception check), thorough REFRAME |
| Typical signals | "Stress test this", "Play devil's advocate", "What could go wrong with...", "Poke holes in..." |
| Goal | Find the strongest objections before opponents do; identify what would have to be true for this to work |

### Creative Exploration

When the user wants to generate new possibilities, not evaluate existing ones.

| Parameter | Setting |
|-----------|---------|
| Mode | 1 (Quick) to encourage movement over analysis |
| Primary strategies | Playful Curiosity, Multiple Representations, 12 Favorite Problems |
| Step emphasis | Heavy REFRAME (generate many framings), light CHALLENGE (don't kill ideas too early) |
| Typical signals | "What else could we do?", "Help me brainstorm", "I want to think differently about..." |
| Goal | Generate genuinely novel framings and connections; surprise the thinker |

### Stuck / Blocked

When the user cannot make progress and needs to get unstuck.

| Parameter | Setting |
|-----------|---------|
| Mode | 1 (Quick) — when stuck, movement matters more than thoroughness |
| Primary strategies | Multiple Representations, Playful Curiosity, First Principles |
| Step emphasis | DEFINE (name what is actually stuck) + REFRAME (find a new angle) only |
| Typical signals | "I'm stuck on...", "I don't know where to start", "I keep going in circles" |
| Goal | Break the impasse by reframing the problem — find a door, not the answer |

---

## 3. Question Batteries

Ready-made questions for each procedure step. Select and adapt as appropriate — do not ask every question for every task.

### DEFINE Questions

- What is the actual claim or idea here, stated as simply as possible?
- What are you trying to do, and why does it matter?
- What is the core tension or contradiction?
- What words are you using that might be labels masking a gap in understanding?
- What is the difference between what you *know* and what you *assume*?
- If you had to explain this to someone in 30 seconds, what would you say?
- What question are you actually trying to answer?

### DECOMPOSE Questions

- What premises does this rest on? List them.
- Which of these premises are verified and which are inherited?
- What would change if premise X were false?
- Where did this framing come from? Is it the only way to frame this?
- What is being taken for granted because "everyone knows" it?
- What are you treating as a constraint that might actually be a choice?
- Is any part of this accepted because of who said it rather than why it's true?

### EXPLAIN Questions

- Can you explain this without using any technical terms?
- Where does your explanation break down or get vague?
- Could you teach this to someone and have them pass a test on it?
- If you had to build this from scratch, what would you need to know that you currently do not?
- What is the *mechanism* — not just the label, but how it actually works?
- Rate your understanding: surface (I can name it), structural (I can describe how it relates to other things), mechanistic (I can explain how it works), generative (I can create new instances or predict behaviour)

### CHALLENGE Questions

- What is the strongest argument against this?
- If a thoughtful critic heard this, what would they say first?
- What evidence would change your mind?
- Are you favouring this because it's right, or because it's comfortable?
- What are you *not* looking at because it would complicate things?
- Is this falsifiable? If nothing could prove it wrong, what does it actually claim?
- Whose authority or prestige is influencing your judgment here?

### REFRAME Questions

- What does this look like from a completely different stakeholder's perspective?
- What analogy from a different domain captures the essential dynamic?
- What if the opposite were true?
- What would this look like in 5 years? In 20 years?
- What is the version of this that a critic would design? A student? A newcomer?
- What changes if you zoom out one level? Zoom in one level?
- What is the most surprising or counterintuitive way to frame this?

### SYNTHESIZE Questions

- What do you now understand that you didn't before?
- What remains genuinely uncertain, and what kind of evidence would resolve it?
- Which of your open questions does this connect to?
- What is the next concrete action this thinking enables?
- If you had to commit to one sentence summarising your position, what is it?
- Is this ready to become a plan or deliverable, or does it need more thinking?

---

## 4. Representation Space Vocabulary

Maps surface statements to underlying thinking problems. Use during ORIENT (Step 1) to identify the real cognitive task.

| Surface Statement | Underlying Thinking Problem |
|---|---|
| "I need to get my head around this policy change" | Map the causal chain from policy intent to operational impact — what changes for whom, and why? |
| "I have an idea but I can't articulate it" | The idea is pre-verbal; use Feynman Technique to force it into explicit claims and expose structural gaps |
| "Everyone says we should do X but I'm not convinced" | Separate the social pressure from the evidence — what is the actual argument for X, independent of consensus? |
| "I don't know where to start" | The problem is unstructured; decompose into components and find the one that, if solved, unlocks the rest |
| "Something feels off about this proposal" | Intuition is detecting a contradiction or missing piece; systematically test each premise until the source of discomfort is located |
| "We keep having the same argument about this" | The disagreement is probably about different premises, not different conclusions; make premises explicit |
| "I need to write this paper but I can't get going" | The block is probably conceptual, not motivational — you don't yet know what you think, so you can't write it |
| "Is this actually a good idea or am I just attached to it?" | Self-deception check — apply Intellectual Honesty strategy, seek disconfirming evidence, imagine the critic |
| "I want to think about this more creatively" | The current framing is constraining the solution space; generate multiple representations to escape the frame |
| "Help me prepare for pushback on this" | Identify the strongest objections, test whether your position survives them, and prepare honest responses |
| "I don't think most people understand what they mean by X" | Names vs Knowledge — the term X is being used as a label without mechanistic understanding; define it operationally |
| "This is too complicated, I need to simplify" | Complexity is real but the explanation is tangled; separate essential complexity from accidental complexity |

---

## 5. Understanding Levels

Use during EXPLAIN (Step 4) to rate and communicate the depth of understanding achieved.

| Level | Name | Definition | Test |
|-------|------|------------|------|
| 1 | **Surface** | Can name it, recognise it, categorise it. Knows the label. | "This is an example of X" |
| 2 | **Structural** | Can describe how it relates to other concepts. Knows the neighbourhood. | "X connects to Y because..." |
| 3 | **Mechanistic** | Can explain how it works — the process, the causal chain, the dynamics. Knows the engine. | "X works by... When you change A, B happens because..." |
| 4 | **Generative** | Can create new instances, predict behaviour in novel situations, teach it, build it. Owns it. | "Here's a new example of X that doesn't exist yet..." / "If conditions changed to Z, X would..." |

Movement between levels is the core work of the EXPLAIN step. Most "understanding" stalls at Level 2 (Structural) — people can talk about how things relate but cannot explain the mechanism or generate new instances.

---

## 6. 12 Favorite Problems Template

For persistent open questions across sessions. The user can provide their own, or build them during SYNTHESIZE.

### How to use

Maintain a set of 3-12 open questions that genuinely matter to you. They should be:
- **Specific enough to test** — "How can we make formative feedback loops work in large cohorts without destroying staff workload?" not "How do we improve feedback?"
- **Open enough to connect** — they should be touchstones that many different ideas can be tested against
- **Genuinely unresolved** — questions you are still actively thinking about, not ones where you have already decided the answer

### During SYNTHESIZE

For each idea or conclusion reached during a Feynman session, test it against the active Favorite Problems:

- Does this idea shed light on any of my open questions?
- Does this change how I would approach any of my open problems?
- Does this suggest a new open question I should add?
- Does this *resolve* an open question (if so, replace it)?

### Template

```
My 12 Favorite Problems:

1. [question]
2. [question]
3. [question]
...
```

If the user has not yet provided their Favorite Problems, invite them to start building the list during SYNTHESIZE. Even 2-3 questions are enough to begin.