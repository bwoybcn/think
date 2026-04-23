# Example: Systems Intervention Brief

A complete worked example showing all phases applied to a realistic workplace challenge.

---

## Scenario

**Challenge:** A mid-size software company (200 people) has a growing quality problem. Customer complaints have doubled over the past year. Leadership responded by adding more QA headcount and implementing stricter code review requirements, but defect rates haven't improved. Engineering teams report feeling burned out and demoralized. The VP of Engineering asks: "Why isn't our quality investment working?"

---

## ORIENT

```
ORIENT
Analysis type:    Recurring failure + Unintended consequences
Mode:             2 (Deep) — Multiple failed interventions, interacting subsystems, high stakes
System boundary:  Engineering organization, product development pipeline, customer experience
Phase plan:       DISCOVER → MAP → DETECT TRAPS → LEVERAGE → ACT → MONITOR
                  Heavy: MAP (find the loops), DETECT TRAPS (explain failed interventions)
```

---

## DISCOVER

### Discovery Questions Asked

1. **Challenge:** Quality defects rising despite doubling QA team and adding code review gates. Customer complaints 2x year-over-year.
2. **Role:** VP of Engineering — decision-maker for engineering process and resourcing.
3. **Key actors:** Engineering teams (6 squads), QA team, Product Management, Customer Support, Leadership/Board.
4. **Tried:** +8 QA hires, mandatory 2-reviewer code review, weekly defect triage meetings, "quality culture" initiative (posters, all-hands talks).

```
DISCOVER
Stocks identified:
  Visible:   Headcount (eng + QA), Backlog size, Defect count, Customer complaints,
             Release frequency, Revenue
  Invisible: Team morale, Institutional knowledge, Code quality (accumulated),
             Trust between eng and leadership, Developer autonomy,
             Psychological safety, Onboarding effectiveness

System boundary:
  IN:  Engineering teams, QA, Product Management, development pipeline, codebase
  OUT: Sales, Marketing, Board (but exerts pressure via revenue targets)
  CROSSES BOUNDARY: Customer feedback, hiring market, revenue pressure from board

Key actors and goals:
  Engineering teams    → Ship features, maintain craft pride, sustainable pace
  QA team              → Catch defects, prove their value through defect counts
  Product Management   → Maximize feature throughput to hit roadmap commitments
  Leadership/Board     → Revenue growth, customer retention, cost control
  Customer Support     → Resolve complaints quickly, reduce ticket volume

Goal conflicts:
  - PM wants feature speed ←→ QA wants thoroughness ←→ Engineers want sustainable pace
  - Leadership wants both more features AND higher quality (no explicit priority)
  - QA's value metric (defects found) is maximized by more defects, not fewer
```

---

## MAP

```
SYSTEM MAP: Quality Crisis
═══════════════════════════

              Feature pressure (from PM/Board)
                        │
                        ▼
  [Developer Time] ──→ Allocated to features ──→ [Feature Output]
        │                                              │
        │    ←── Code review burden ◄──────────────────┘
        │              │
        ▼              ▼
  Time for quality ──→ [Code Quality] ──→ [Defect Rate]
  (shrinking)              │                    │
                           │                    ▼
                     ~~(6mo delay)~~    [Customer Complaints]
                           │                    │
                           ▼                    ▼
                    [Developer Morale]    Leadership alarm
                           │                    │
                           ▼                    ▼
                      [Attrition] ──→   Add process/gates
                           │                    │
                           ▼                    ▼
                   [Institutional         More burden on
                    Knowledge LOSS]       remaining devs
                           │                    │
                           └────────────────────┘

LOOPS:
  R1 (-) Quality death spiral:
    Feature pressure → Less time for quality → More defects → Leadership alarm →
    More process/gates → More developer burden → Less time for quality

  R2 (-) Knowledge drain:
    Low morale → Attrition → Knowledge loss → More defects → More pressure →
    Lower morale

  R3 (-) QA perverse incentive:
    More defects found → QA appears valuable → More QA hires → Defects caught later
    (not prevented) → Dev teams don't build quality in → More defects created

  B1 Hiring response:
    Attrition → Below target → Hiring → New hires → (DELAY: 6mo onboarding) →
    Headcount recovers — BUT institutional knowledge does NOT recover

  B2 Code review gate:
    Defects detected → Stricter review → Fewer defects escape — BUT slower delivery →
    More feature pressure → Corners cut elsewhere

DELAYS:
  - New QA hire → productive: 3-4 months
  - New developer hire → productive: 4-6 months (codebase learning)
  - Code quality investment → defect rate reduction: 6-12 months
  - Attrition of senior dev → visible quality impact: 3-6 months (delayed by backfill illusion)
  - "Quality culture" initiative → behavior change: 12-18 months (if ever)

Dominant loops: R1 (quality death spiral) and R2 (knowledge drain) are currently dominant
Dormant loops: B2 (code review) is active but too weak to overcome R1
```

---

## DETECT TRAPS

```
DETECT TRAPS
Active traps:

  SHIFTING THE BURDEN (Archetype 6):
    QA headcount is the external quick fix. The fundamental solution is engineering teams
    building quality in (testing, refactoring, design quality). Each QA hire reduces the
    pressure on engineering to own quality, eroding their quality capability further.
    The more QA you add, the less engineers feel responsible for quality.
    Escape route: Shift QA role from "catching defects" to "coaching quality practices."
      Taper QA-as-safety-net while investing in engineer-owned testing.
    Resistance from: QA team (identity threat), PM (fears slower short-term output),
      some engineers (comfortable not owning quality)

  SEEKING THE WRONG GOAL (Archetype 7):
    QA's implicit metric is "defects found." This metric is maximized by more defects,
    not fewer. The real goal (defects prevented) is unmeasured. Code review counts
    (comments per PR) reward thoroughness theater, not actual quality impact.
    Escape route: Redefine quality metrics. Track "defects escaped to production" (not
      "defects found in QA"). Track "time to resolve" not "tickets closed."
    Resistance from: QA team (current metric makes them look valuable), reporting
      systems built around current metrics, leaders who use current dashboards

  DRIFT TO LOW PERFORMANCE (Archetype 3):
    "Defect rate is only 10% worse than last quarter" has replaced "defect rate should be
    at industry benchmark X." Standards anchored to recent (degraded) performance, not
    absolute quality targets.
    Escape route: Set quality targets based on external benchmarks and customer
      expectations, not year-over-year improvement from a declining baseline.
    Resistance from: Teams whose current performance looks acceptable under eroded
      standards, leaders who set "realistic" targets
```

---

## LEVERAGE

```
LEVERAGE
Current effort distribution:
  Level 12 (Parameters): QA headcount (+8), code review requirement (2 reviewers)
  Level 10 (Structures): Weekly defect triage meetings, new QA positions in org chart
  Level 12 (Parameters): "Quality culture" posters and talks (parameter-level: slogans)

  → 100% of effort at levels 10-12. Zero effort at levels 9-1.

Top interventions (ranked by leverage × feasibility):

  1. Level 6 (Information Flows): Make escaped-defect data visible to engineering squads
     Each squad sees their own defect-escape rate weekly, alongside customer impact
     (not just defect counts, but "3 customers churned due to Bug #1247").
     Why it works: Connects developer decisions directly to customer consequences.
     Currently, engineers never see what happens after code ships. Adding this
     information flow activates a natural balancing loop (see impact → care more →
     write better code) without adding process burden.
     Feasibility: HIGH — data exists in support system, just needs dashboard + routing
     Resistance: Low. Engineers generally want to see impact of their work.
     Time to effect: 4-8 weeks for dashboard, 2-3 months for behavior change

  2. Level 5 (Rules): Redefine QA role from "gate" to "coach"
     QA stops being the last line of defense. Instead, QA embeds in squads to teach
     testing practices, review test coverage, and help engineers own quality. QA success
     metric changes from "defects caught" to "defects prevented" (measured by declining
     escaped-defect rate per squad over time).
     Why it works: Breaks the Shifting the Burden trap. Builds internal quality capability
     instead of external dependency. Changes the reinforcing loop from "QA catches →
     devs don't learn" to "QA coaches → devs get better → fewer defects to catch."
     Feasibility: MEDIUM — requires QA team buy-in and identity shift
     Resistance: QA team (existential threat to current role), some PMs (fear of
     short-term disruption)
     Time to effect: 3-6 months for role transition, 6-12 months for measurable
     quality improvement

  3. Level 3 (Goals): Decouple feature speed from quality
     Leadership explicitly prioritizes: "We ship fewer features at higher quality"
     rather than "We ship more features AND higher quality." Make the trade-off
     visible and chosen, not hidden and hoped away.
     Why it works: Eliminates the root Policy Resistance. Currently, every actor
     optimizes for a different goal because leadership hasn't chosen. Making the
     goal explicit aligns all downstream behavior.
     Feasibility: MEDIUM-LOW — requires board-level conversation and courage
     Resistance: PM team (roadmap commitments), Board (revenue growth expectations),
     Sales (promised features to customers)
     Time to effect: Immediate behavioral shift once communicated, 6-12 months
     for full cultural alignment

  4. Level 9 (Delays): Shorten feedback from customer impact to dev decisions
     Currently: defect → customer complaint (days) → support ticket (days) →
     triage meeting (weekly) → prioritized (weeks) → dev sees it (weeks).
     Total delay: 3-6 weeks. Propose: automated defect-to-squad routing within 24h.
     Why it works: Reduces the delay that causes overshoot. Devs learn from mistakes
     while the context is still fresh.
     Feasibility: HIGH — tooling exists (PagerDuty, Jira automation)
     Resistance: Low
     Time to effect: 2-4 weeks to implement, immediate feedback improvement
```

---

## ACT

```
ACT
Phase 1 — Quick wins (weeks 1-4):
  INTERVENTION: Escaped-defect dashboard per squad (Level 6)
    Action: Build dashboard showing each squad's defects that reached customers,
    with customer impact narrative (not just bug ID). Post in squad channels weekly.
    Target loop: Creates new balancing loop (see impact → improve quality)
    Leading indicator: Engineers referencing customer impact in sprint planning within 4 weeks

  INTERVENTION: Shorten defect feedback loop (Level 9)
    Action: Configure automated routing of customer-reported defects to originating
    squad within 24 hours. Include customer quote and business impact.
    Target loop: Reduces delay in B2, making it more effective
    Leading indicator: Median time from customer report to dev awareness drops from
    weeks to days

Phase 2 — Structural shifts (months 2-6):
  INTERVENTION: QA role transition from gate to coach (Level 5)
    Action: Pilot with 2 squads. Embed QA member as quality coach. QA writes no
    production tests — instead pairs with developers on test strategy, reviews test
    coverage, runs "quality retrospectives." Success metric: squad's escaped-defect
    rate, not QA's defect-found count.
    Target loop: Breaks R3 (QA perverse incentive), reverses Shifting the Burden
    Delay awareness: First 2 months will feel worse (engineers learning, QA adjusting).
    Defect rates may temporarily rise. This is expected. Do not revert.
    Leading indicator: Engineer-written test coverage increasing in pilot squads
    Resistance plan: Frame as "QA promotion" not "QA elimination." Coach role is
    higher-status than gatekeeper role. Pilot first to build evidence.

Phase 3 — Deep leverage (months 6+):
  INTERVENTION: Explicit quality-first goal from leadership (Level 3)
    Action: VP presents to board: "We are choosing quality over feature velocity for
    the next 2 quarters. Here is the customer retention data that justifies this."
    Reduce committed roadmap by 30%. Redirect capacity to quality investment.
    Target loop: Eliminates the root tension in R1 (feature pressure vs quality time)
    Resistance plan: Use Phase 1 data (customer impact dashboard) to build the case.
    Show: "Feature X we shipped caused Y customer churn that cost Z revenue."
    Make the cost of speed visible before asking to slow down.
    Adaptive trigger: If escaped-defect rate hasn't declined 25% by month 9,
    escalate to Level 2 (paradigm) — examine whether leadership truly believes
    quality drives growth, or just says so.
```

---

## MONITOR

```
MONITOR
Stock tracking (monthly):
  - Escaped-defect rate per squad (primary quality indicator)
  - Customer complaint volume (lagging indicator)
  - Developer morale survey score (leading indicator for attrition)
  - Senior developer retention rate (knowledge stock proxy)
  - Engineer-written test coverage % (capability building proxy)

Loop dominance tracking:
  - Is R1 (quality death spiral) weakening? Signal: defect rate stabilizing or declining
  - Is the new balancing loop (impact visibility → quality improvement) activating?
    Signal: engineers referencing customer data in planning
  - Is R2 (knowledge drain) slowing? Signal: attrition rate declining, morale improving

Delay awareness:
  - Dashboard (Level 6): expect behavior change in 2-3 months, not 2-3 weeks
  - QA coaching (Level 5): expect 2-month dip before improvement. DO NOT REVERT during dip.
  - Goal realignment (Level 3): cultural shift takes 6-12 months. Leading indicator is
    leadership language changing ("we chose to defer Feature X for quality" vs "we couldn't
    ship Feature X because of quality problems")

Adaptive triggers:
  - If escaped-defect rate hasn't declined 15% by month 6 → accelerate QA coaching rollout
    to all squads, investigate whether information flow is actually reaching developers
  - If developer morale hasn't improved by month 4 → interview developers, check if new
    processes are adding burden without perceived benefit
  - If board pushes back on quality-first goal → use customer retention data to quantify
    the revenue cost of current quality level, reframe as revenue protection
```

---

## SYSTEMS INTERVENTION BRIEF (One-Page Summary)

```
SYSTEMS INTERVENTION BRIEF
═══════════════════════════
Challenge: Defect rates rising despite doubled QA investment; engineering burnout increasing
System boundary: Engineering org, product pipeline, customer experience feedback
Date: 2026-03-29

SYSTEM MAP
                Feature pressure
                      │
                      ▼
  [Dev Time] ──→ features ──→ [Code Quality] ──→ [Defects] ──→ [Complaints]
       ▲                          │                   │              │
       │                     ~~(6mo)~~                │              │
       │                          ▼                   ▼              ▼
       │                     [Morale] ──→ [Attrition] ──→ [Knowledge↓]
       │                                                        │
       └────────────── More process/gates ◄─── Leadership alarm ◄┘

  R1(-) Quality death spiral | R2(-) Knowledge drain | R3(-) QA perverse incentive

ACTIVE TRAPS
  1. Shifting the Burden: QA-as-gate erodes engineering quality ownership
  2. Seeking the Wrong Goal: "Defects found" metric rewards more defects, not fewer
  3. Drift to Low Performance: Standards anchored to declining baseline

TOP 3 LEVERAGE POINTS
  1. Level 6: Escaped-defect dashboard connecting dev decisions to customer impact
  2. Level 5: QA role shift from gate to coach (breaks burden-shifting)
  3. Level 3: Explicit quality-first goal from leadership (resolves goal conflict)

ACTION PLAN
  Phase 1 (wks 1-4):  Dashboard + fast defect routing → engineers see customer impact
  Phase 2 (mo 2-6):   QA coaching pilot → build internal quality capability
  Phase 3 (mo 6+):    Leadership quality-first declaration → align all actors

KEY DELAYS TO RESPECT
  QA coaching: 2-month performance dip expected — do not revert
  Code quality → defect reduction: 6-12 months — track test coverage as leading indicator
  Goal alignment → culture change: 6-12 months — track leadership language

MONITORING
  Primary: Escaped-defect rate per squad (monthly)
  Leading: Engineer test coverage %, morale survey, customer impact references in planning
  Trigger: If no 15% defect decline by month 6 → accelerate coaching, investigate info flow
```
