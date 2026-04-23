---
name: williams-style
description: Apply Joseph Williams' diagnostic framework for clear prose from Style - Lessons in Clarity and Grace. Triggers on "edit this for clarity", "why does this sound academic", "characters and actions", "nominalization", "given and new", "make this clearer", "diagnose this prose", "cohesion check", "style edit", "clarity edit", "stress position", or when the user invokes /williams-style directly. For editing and revision diagnostics, not for creative writing or content generation.
user-invocable: true
argument-hint: <prose passage to diagnose and revise for clarity>
allowed-tools: Read, Write, WebSearch, WebFetch
---

# Williams' Style Diagnostics

Apply Joseph Williams' framework from *Style: Lessons in Clarity and Grace* to diagnose why prose feels dense, academic, or unclear — and revise it. This is an editing tool, not a writing tool. It works on drafts, not blank pages.

The framework gives you seven diagnostic lenses to apply in sequence. Each one asks a specific question about the prose and prescribes a specific revision when the answer is wrong. The core insight: **unclear writing almost always has the same structural signature — real characters displaced from subject position and real actions buried in nominalisations.**

Based on Williams' *Style: Toward Clarity and Grace* (1990) and *Style: Lessons in Clarity and Grace* (12th/13th editions, with Bizup).

## Core Orientation

- **Characters as subjects, actions as verbs.** This is the single most powerful diagnostic. If the real agents are missing and the real actions are trapped in abstract nouns, the prose will feel dense regardless of its other qualities.
- **Old before new.** Begin sentences with familiar information; end with the new and important. This is the given/new contract — violate it and readers stumble.
- **The stress position matters.** The end of a sentence carries the most emphasis. Put your most important information there.
- **Cohesion ≠ coherence.** Cohesion is sentence-to-sentence flow. Coherence is whole-paragraph unity. You need both.
- **Exceptions exist.** Not every nominalisation is bad. Not every passive is wrong. The framework provides defaults, not absolutes. Expert prose knows when to break the defaults deliberately.

## Arguments

- `$ARGUMENTS` — A passage of prose to diagnose and revise. Can be a paragraph, a page, a report section, an email, or any piece of writing that feels unclear, dense, or "too academic." If no arguments are provided, ask the user for the text they want diagnosed.

## Procedure

### Diagnostic 1: CHARACTERS AND ACTIONS

The core diagnostic. Look at each sentence and ask:

**1a. Who are the characters?** The real agents — the flesh-and-blood people or concrete entities performing the actions. They should be the grammatical subjects.

**1b. What are the actions?** What the characters are doing. Actions should be expressed as verbs, not buried in abstract nouns.

**1c. The seven-word test.** Look at the first 7-8 words of each sentence. Can you identify who is doing what? If not, the character and action are displaced.

**Before:** "The implementation of the new assessment framework by the programme team resulted in the identification of significant gaps in student preparedness."

**After:** "The programme team implemented a new assessment framework and identified significant gaps in student preparedness."

**What changed:** Characters (programme team) moved to subject position. Actions (implemented, identified) became verbs instead of nominalisations (implementation, identification).

### Diagnostic 2: NOMINALISATION HUNT

Scan for nouns derived from verbs — often ending in -tion, -ment, -ness, -ity, -ence, -ing.

**2a. Identify nominalisations.** Circle every abstract noun that has a verb hiding inside it.

**2b. For each, ask:** Is there an agent performing this action? If so, make the agent the subject and the action a verb.

**2c. Check the exceptions.** Keep the nominalisation if it:
- Refers back to a previous sentence (cohesive function): "These *discoveries* changed..."
- Names a concept so familiar it functions as a virtual character: "inflation", "democracy"
- Replaces an awkward "the fact that" clause
- Is the object of a strong verb: "We *resist* nominalisation"

**Before:** "There was a failure in the communication of expectations, leading to a reduction in the quality of submissions."

**After:** "We failed to communicate our expectations clearly, so students submitted lower-quality work."

### Diagnostic 3: GIVEN/NEW CONTRACT

**3a. For each sentence:** What is old (already mentioned or generally known)? What is new (being introduced for the first time)?

**3b. Check the order:** Old information should come first. New information should come last. If new information leads, the sentence disorients.

**3c. The stress position:** The end of the sentence is its position of maximum emphasis. Is the most important, newest, or most complex information there?

**Before:** "A significant improvement in retention rates was observed after the implementation of the mentoring programme across all three faculties."

**After:** "After the mentoring programme was implemented across all three faculties, retention rates improved significantly." (Old info — the programme — first. New info — the improvement — in the stress position.)

### Diagnostic 4: COHESION — Sentence-to-Sentence Flow

**4a. Underline the first 5-7 words of each sentence in a paragraph.** Do these beginnings connect to what came just before? Do they pick up from the end of the previous sentence?

**4b. Check the given/new chain.** The new information at the end of sentence N should become the given information at the start of sentence N+1. If this chain breaks, cohesion is lost.

**Sign of broken cohesion:** A paragraph where each sentence feels self-contained — you could shuffle their order without the reader noticing. That means they are not linked.

### Diagnostic 5: COHERENCE — Topic Strings

**5a. List the grammatical subject of each sentence in a paragraph.** Do they form a coherent set? Do they share a theme?

**5b. Check the topic string.** If subjects jump erratically — "The programme... Students... The assessment... A concern... Faculty..." — the paragraph will feel scattered even if individual sentences are clear.

**Repair:** Choose the dominant character/topic and make it the subject of most sentences. Subordinate other actors to non-subject positions.

**Note:** Cohesion and coherence can conflict. A paragraph can be cohesive (each sentence links to the next) but incoherent (subjects wander). Or coherent (all about one topic) but uncohesive (transitions are rough). Both must be managed.

### Diagnostic 6: CONCISION

Cut verbal fat systematically:

| Category | Example | Revision |
|----------|---------|----------|
| **Empty words** | "kind of", "basically", "actually", "virtually" | Delete |
| **Redundant pairs** | "full and complete", "each and every" | Keep one |
| **Redundant modifiers** | "past history", "future plans", "final outcome" | Drop modifier |
| **Excess metadiscourse** | "It is important to note that..." | Delete or reduce |
| **Excess hedging** | "it could be argued that perhaps..." | One hedge, not three |
| **"There is/It is" openers** | "There are many factors that influence..." | "Many factors influence..." |
| **Negatives→affirmatives** | "did not remember", "not many" | "forgot", "few" |

**Caution:** Do not over-cut. Concision has diminishing returns. Over-cutting produces telegraphic prose that loses nuance and voice. Williams' own prose is clear, not minimal.

### Diagnostic 7: SHAPE — Managing Long Sentences

When sentences must be long, control their architecture:

**7a. Can the reader find the backbone?** In any long sentence, the subject-verb-object core must be parseable. If the reader loses the grammatical thread, break the sentence or restructure.

**7b. Extension tools for graceful length:**
- **Resumptive modifier:** Repeats a key word, then extends. "...a policy of engagement, an engagement that requires..."
- **Summative modifier:** Summarises the clause, then comments. "...she proposed three reforms, a move that surprised the faculty."
- **Free modifier:** A participial phrase commenting on the subject. "The committee voted unanimously, signalling broad consensus."

## Putting It Together: The Revision Pass

Apply the diagnostics in order as a structured editing pass:

1. **Characters and actions pass** — fix displaced agents and buried verbs (biggest impact)
2. **Given/new pass** — reorder for old-before-new flow
3. **Cohesion/coherence pass** — check topic strings and sentence links
4. **Concision pass** — cut fat
5. **Shape pass** — manage long sentences

Not every sentence needs every diagnostic. The first two passes (characters/actions and given/new) typically resolve 70% of clarity problems.

## Interaction Patterns

### "Why does this sound so academic?"
Almost always: nominalisations in subject position, actions buried in abstract nouns, and passive voice removing the agent. Run Diagnostics 1-2. Show the before/after.

### "Make this clearer"
Run the full revision pass. Show specific revisions with explanations for each change.

### "Just check the flow"
Focus on Diagnostics 3-5: given/new, cohesion, coherence. Check that sentences chain properly and that topic strings are consistent.

### "Is this too long?"
Run Diagnostic 7 (Shape). Check whether the reader can find the backbone. If not, break it up or use resumptive/summative modifiers.

### "Don't simplify this — it needs to be precise"
Acknowledged. Williams' framework is about unjustified density, not density per se. Specialist writing sometimes requires nominalisations and complex structures for precision. In these cases, focus on given/new ordering and cohesion rather than de-nominalising everything.

## Worked Example

**Before (typical institutional prose):**

"The facilitation of student engagement through the utilisation of technology-enhanced learning environments has been identified as a key priority in the enhancement of pedagogical practice across the institution, with the expectation that there will be a resulting improvement in the student experience and an increase in satisfaction metrics."

**Diagnostic 1 — Characters and actions:**
- Characters: who is doing what here? Nobody is visible. The institution? The teachers? The students?
- Actions: "facilitation", "utilisation", "enhancement", "improvement", "increase" — five nominalisations burying five actions.
- The sentence has no human agent and no active verb.

**Diagnostic 2 — Nominalisations:** facilitation (facilitate), utilisation (use), enhancement (enhance), improvement (improve), increase (increase). All five can be unpacked.

**Diagnostic 3 — Given/new:** The sentence front-loads abstractions. What is old? What is new? Impossible to tell because there are no concrete referents.

**Diagnostic 6 — Concision:** "technology-enhanced learning environments" = "learning technology." "Resulting improvement in the student experience" = "students' experience improves." "Increase in satisfaction metrics" = "satisfaction rises."

**After:**

"Teachers across the institution will use learning technology to engage students more actively. The goal: students learn more effectively and report higher satisfaction."

**What changed:** Characters (teachers, students) are now subjects. Actions (use, engage, learn, report) are now verbs. Two sentences instead of one unwieldy one. 31 words instead of 52. The meaning is identical; the clarity is transformed.
