# Think — Structured Thinking Skills for Claude Code

A collection of 15 structured thinking frameworks for [Claude Code](https://claude.ai/claude-code), each modelled on a specific thinker's operationalisable system. Invoke `/think` to get routed to the right framework, or call any skill directly by name.

## What this is

Each skill turns Claude into a specific thinking partner — not just someone who knows about a thinker, but a practitioner who applies their method step by step to your actual problem. The skills have:

- **Named moves** — discrete operations you perform (not just ideas to think about)
- **Structured output blocks** — so you can see the analysis taking shape
- **Mode selection** — quick or deep depending on stakes and complexity
- **Worked examples** — grounded in real-world professional contexts
- **Designed complementarities** — skills that work as pairs and sequences

## The Skills

### `/think` — Router
Describe your situation. Get routed to the right framework or recommended sequence.

### Understand
| Skill | Thinker | For |
|-------|---------|-----|
| `/feynman` | Richard Feynman | Deep understanding — explain simply, find gaps, test comprehension |
| `/polya` | George Pólya | Problem-solving — structured heuristics when you don't know where to start |

### Judge
| Skill | Thinker | For |
|-------|---------|-----|
| `/munger` | Charlie Munger | Avoiding catastrophic errors — inversion, mental models, lollapalooza effects |
| `/kahneman` | Daniel Kahneman | Bias-hunting — systematic audit, reference-class forecasting, decision hygiene |
| `/klein` | Gary Klein | Expert intuition — situation assessment, premortem, expertise validation |

### Strategise
| Skill | Thinker | For |
|-------|---------|-----|
| `/rumelt` | Richard Rumelt | Strategy diagnosis — bad strategy detection, finding the crux, building the kernel |
| `/martin` | Roger Martin | Strategic choice — integrative thinking, choice cascade, "what would have to be true" |
| `/systems-thinking` | Donella Meadows | Systems dynamics — feedback loops, leverage points, system traps |

### Design
| Skill | Thinker | For |
|-------|---------|-----|
| `/backward-design` | Wiggins & McTighe | Curriculum design — start from understanding, design evidence, then plan experiences |
| `/laurillard` | Diana Laurillard | Learning design evaluation — does this technology/activity support genuine learning? |
| `/jobs-to-be-done` | Clayton Christensen | User understanding — what job are people hiring this to do? |
| `/alexander-patterns` | Christopher Alexander | Design vocabularies — pattern languages that compose into coherent wholes |

### Test
| Skill | Thinker | For |
|-------|---------|-----|
| `/popper` | Karl Popper | Claim evaluation — falsifiability, severe tests, conjectures and refutations |

### Communicate
| Skill | Thinker | For |
|-------|---------|-----|
| `/williams-style` | Joseph Williams | Prose clarity — characters/actions, nominalization diagnosis, given/new contract |

## Designed Pairs and Sequences

- **Kahneman + Klein**: "When is my intuition wrong?" vs "When should I trust it?" The expertise audit bridges them.
- **Rumelt → Martin**: Diagnose the challenge first, then structure the choices.
- **Backward-design → Laurillard**: Design WHAT to teach, then evaluate HOW the learning happens.
- **Feynman → Popper**: Understand something deeply, then test whether the claims hold up.
- **Jobs-to-be-done → Backward-design → Laurillard**: What job does the course do? → Design for understanding → Evaluate the learning activities.

## Installation

### Quick install (recommended)

```bash
# Clone into your Claude Code skills directory
git clone https://github.com/garethellisuk/think.git ~/.claude/skills-think

# Run the install script
cd ~/.claude/skills-think && bash install.sh
```

### Manual install

Copy the `skills/` subdirectories into your Claude Code skills directory:

```bash
cp -r skills/* ~/.claude/skills/
```

### Verify

After installation, type `/think` in Claude Code. You should see the router skill activate.

## Uninstall

```bash
# Remove installed skills
cd ~/.claude/skills-think && bash uninstall.sh

# Remove the cloned repo
rm -rf ~/.claude/skills-think
```

## Requirements

- [Claude Code](https://claude.ai/claude-code) CLI, desktop app, or IDE extension
- No other dependencies

## Licence

MIT — see [LICENSE](LICENSE).

## Credits

Each skill is grounded in the primary sources of its respective thinker. See [RESEARCH_BRIEFS.md](RESEARCH_BRIEFS.md) for the full research provenance.

Built with Claude Code.
