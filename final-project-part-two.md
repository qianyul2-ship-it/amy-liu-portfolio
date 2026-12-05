| [Home](README) | [Data Viz Examples](dataviz-examples) | [Critique by Design](critique-by-design) | [Final Project I](final-project-part-one) | [Final Project II](final-project-part-two) | [Final Project III](final-project-part-three) |

# Final Project Part II: What Should We Show?

**Storyboard, draft data visualizations and user research**

> **Final data story:** [Hard to Understand, Harder to Want](https://hard-to-want.vercel.app/) · Previous: [Part I](final-project-part-one) · Next: [Part III](final-project-part-three)

**On this page:** [What changed since Part I](#1-what-changed-since-part-i) | [Storyboard](#2-storyboard) | [Draft visualizations](#3-draft-data-visualizations) | [User research protocol](#4-user-research-protocol) | [Persona walkthrough](#5-persona-walkthrough-simulated-interviews) | [Design changes](#6-design-changes-for-part-iii) | [Data and code](#7-data-code-and-method)

---

## 1. What changed since Part I

**One audience, not two.** Part I spoke to young adults choosing a plan *and* to product teams designing comparison pages. This version speaks to **product and design people**: PMs, UX designers and analysts who build pages where users compare complex products. The reader still plays the user for the first two screens, but only so they feel the problem they are being asked to design for.

**Why individual-market plans.** Graduate students and young professionals usually get coverage through a university or employer, and an employer often pays most of the premium, so the numbers in this story would not carry over directly to their own plan. For a product audience, that stops being a problem. The individual marketplace is the clearest case of the design challenge: dozens of plans side by side, no HR department to explain them, and the comparison page is the only help a user gets. The story uses two real 2026 plans sold in Pittsburgh by the same insurer on the same network, so they differ only in the premium/deductible trade-off, which is the same trade-off employer plans ask people to make.

**A sharper argument: numbers *and* words.** Part I argued that people are moved by "the number that's about them." Reworking the story showed that this only covers half of persuasion:

- **Numbers help people choose correctly.** An experiment found that showing people the range of yearly costs they could face, instead of a plan table, cut wrong choices from 50% to 24% ([Samek & Sydnor, 2020](https://www.nber.org/papers/w28003)).
- **Words help people care and act.** A number alone doesn't say what it means for someone's life, why it matters now, or whether to trust it. That part has less direct evidence, so it becomes the hypothesis my interviews test.

**Other changes from feedback:**

- **Before/after** (suggested in feedback): the story opens with the plan table as most pages show it (Figure 1) and ends with the same two plans shown three ways: terms, numbers, and numbers with words (Figure 6).
- **Showing the confusing presentation itself**: Figure 1 shows the real terms of both plans and the questions a user is left with.
- **Research behind the one-sentence summary**: see below.
- **Call-out statistics**: each chart leads with one big number (70 of 100; 27 of 100; $2,000 vs. $10,600; 50% → 24%).
- **Real data everywhere**: Part I had placeholders in two figures; every chart now uses real numbers.

> **One-sentence summary:** Numbers tell people which option fits them; words tell them why it matters to their life, so a good comparison page needs both: lead with the user's own number, then one plain sentence about what it means. The first half rests on experimental evidence ([Samek & Sydnor, 2020](https://www.nber.org/papers/w28003)) and on research showing most people misread plan terms ([Loewenstein et al., 2013](https://www.cmu.edu/news/stories/archives/2013/august/aug1_understandinghealthinsurance.html); [Bhargava, Loewenstein & Sydnor, 2017](https://doi.org/10.1093/qje/qjx011)); the second half is what this project's user research tests.

---

## 2. Storyboard

![Storyboard of eight screens: hook, try it, reveal, why it's hard, who needs what, evidence, three versions, call to action](figures/storyboard.png)

| Screen | What the reader sees | What they should take away |
| --- | --- | --- |
| 1. Hook | Title, and an invitation to play the user | "This is about how we present choices." |
| 2. Try it | Figure 1: the plan table, with a prompt to pick one | Every number is there; the answer isn't. |
| 3. Reveal | Figure 2: yearly cost of both plans across medical bills | 70 of 100 should pick Plan A, but the table can't tell a user which group they're in. **This is the turning point.** |
| 4. Why it's hard | Figure 3: published research | Users can't do the math the table asks of them. |
| 5. Who needs what | Figure 4: two groups the table fails | Frequent users need their yearly total; people with little saved need the worst case. |
| 6. Evidence | Figure 5: experiment results | Showing yearly costs halves wrong choices. Numbers help people choose. |
| 7. Three versions | Figure 6: terms, numbers, numbers + words | Does a plain sentence about what the number means make people want to act? |
| 8. Call to action | Figure 7: four questions for product teams | Relevance, uncertainty, decision impact, motivation; then A/B test. |

**Medium:** at this stage the final story was planned as a scrolling story in Shorthand with interactive Tableau Public charts (Part I proposed a GitHub page with Tableau). The final version became a custom website with embedded Tableau Public views; see [Part III](final-project-part-three). These drafts were built in Python from the data in this repository so that every number is reproducible.

---

## 3. Draft data visualizations

All charts use real data. Plan A and Plan B are two 2026 plans sold in Allegheny County by UPMC on the same network; premiums are for a 26-year-old.

### Figure 1: Which plan would you choose? (before)

![Plan comparison table for Plan A (Bronze) and Plan B (Gold) with four questions a user is left with](figures/fig1_before_plan_table.svg)

Plan A costs $247 a month with a $6,700 deductible; Plan B costs $342 with a $1,000 deductible. The table is accurate but leaves the user to work out what it means for them.

### Figure 2: 70 of 100 should pick Plan A. The table can't tell you which group you're in.

![Line chart of total yearly cost for both plans across medical bills, crossing at $2,633](figures/fig2_cost_curves.svg)

Below $2,633 in medical bills a year, Plan A is cheaper; above it, Plan B is. About 70 of 100 people aged 22–30 spend less than that, so Plan A is the right choice for most of them. The problem is not that people pick Plan A; it's that nothing on the table tells a user whether they are one of the 70 or one of the 30.

### Figure 3: It's not just you

![Icon array showing 14% understood four basic terms, and a bar showing 61% chose a worse plan](figures/fig3_research.svg)

Published research: only 14% of insured adults understood four basic terms, and 61% of employees at one firm chose a plan that was worse for them in every case.

### Figure 4: Different people need a different number first

![Two panels: extra cost for frequent users if they pick the lowest premium, and $2,000 in emergency money vs. plan worst cases](figures/fig4_who_needs_what.svg)

Left: if everyone aged 22–30 picked the lowest-premium plan among all 72 plans in the county, 27 of 100 would pay at least $1,000 more than their best plan, and 7 in 10 of those people saw a doctor five or more times that year. Right: about half of adults under 35 couldn't raise $2,000 within a month, while a Bronze plan's worst case is $10,600. Each group needs a different number first.

### Figure 5: Showing people what they'd pay halves the wrong choices

![Bar chart: 50% chose a dominated plan with the table only, about 35% with an expected cost, 24% with a range of yearly costs](figures/fig5_evidence.svg)

In an online experiment with 692 U.S. adults, half of those who saw only a plan table chose a plan that was worse for them in every case. Adding a single expected cost helped somewhat; showing the range of possible yearly costs cut wrong choices to 24%. The study measured choosing correctly, not motivation, which is why the words in Figure 6 are tested in interviews.

### Figure 6: Terms, numbers, or numbers with words

![Three mockups side by side: the plan table, yearly totals, and yearly totals with plain-language guidance and a call to action](figures/fig6_three_versions.svg)

The same two plans as three pages. Version 2 shows the yearly totals for a typical year, a bad year and the worst case. Version 3 adds sentences that say who each plan fits, what it saves them, how to tell which group they're in, and why a bad year matters, without scare language.

### Figure 7: Before you design a comparison page, ask four questions

![Checklist of four questions: relevance, uncertainty, decision impact, motivation](figures/fig7_checklist.svg)

The call to action for product teams. Questions 1–3 draw on the experimental evidence; question 4 (motivation) is this project's hypothesis.

---

## 4. User research protocol

### Research goals

1. **Comprehension:** can readers understand each chart on their own?
2. **The turning point:** after Figure 2, do readers see what's wrong with the plan table, or do they conclude the table is fine because most people should pick Plan A anyway?
3. **Numbers vs. words:** which of the three versions in Figure 6 helps them choose, and which makes them want to act? Do the sentences in version 3 add trust and motivation, or feel like marketing?
4. **Usefulness:** would they use the four questions in their own product work?
5. **Relevance of the example:** does the individual-market example feel relevant, or does it get in the way?

### a. Target audience

People who build, or are training to build, consumer products where users compare options: product managers, UX and product designers, and data or business analysts. This includes graduate students preparing for these roles, who are also the readers of this portfolio.

### b. Finding representative interviewees

- **Who:** at least three people, chosen to cover different angles of the audience:
  - one or two graduate students preparing for product or analytics roles (e.g., Heinz MISM or Information Systems);
  - one person with design or HCI training;
  - if possible, one person who has worked as a PM or designer.
- **Screening:** has worked on or studied a product where users compare options (pricing pages, plan pickers, checkout); has not seen this project before. A mix of people who have and haven't chosen a health plan themselves.
- **How:** recruited through class and program networks and former internship contacts. Interviews take 25–30 minutes, in person or by video, using the storyboard and figures on this page.
- **Privacy:** participants are described only by role and age range. No names, employers or other identifying details are recorded, and notes are kept without names.

### c. Interview script

**Introduction (2 min):** "I'm working on a data story about how comparison pages present complex choices. I'll show you some draft screens and ask what you see. There are no wrong answers; I'm testing the charts, not you. Please think aloud."

**Warm-up (3 min)**

1. What kind of product work do you do, or want to do?
2. Have you ever chosen a health plan yourself? What did you look at first?
3. Think of a product page that helped you choose between options. What did it do well?

**Part 1: playing the user (5 min)**

| Goal | Screen shown | Questions to ask |
| --- | --- | --- |
| 2 | Figure 1 (plan table) | Which plan would you pick, and why? How confident are you, from 1 to 5? What's missing that you'd want to know? |
| 1, 2 | Figure 2 (cost curves) | What do you notice first? Does this change your choice? |
| 2 | Figure 2 | **Most people should pick Plan A anyway. Is the original table still fine? Why or why not?** |

**Part 2: the evidence (5 min)**

| Goal | Screen shown | Questions to ask |
| --- | --- | --- |
| 1 | Figure 3 (research) | In your own words, what does this say? Anything surprising? |
| 1 | Figure 4 (who needs what) | What is the main point? Is anything confusing or hard to read? Which group do you identify with? |
| 1, 3 | Figure 5 (experiment) | What does this chart tell you about what to show users? Do you find it convincing? |

**Part 3: numbers vs. words (8 min)**

Show the three versions of Figure 6 one at a time, in a different order for each person, then side by side.

| Goal | Questions to ask |
| --- | --- |
| 3 | For each version: which plan would you pick, and how confident are you (1–5)? |
| 3 | Which version helps you **decide**? Which makes you most **want to act**, e.g., click "Estimate my year"? Are those the same version? |
| 3 | Which version do you **trust** most? Did any sentence feel like a sales pitch or a scare tactic? |
| 3 | Point to the one sentence in version 3 that matters most to you, and the one you'd cut. |
| 3 | If you were shipping this page, which version would you ship, and what would you change? |
| 5 | These are individual-market plans, not employer plans. Did that matter to you? |

**Part 4: wrap-up (4 min)**

| Goal | Questions to ask |
| --- | --- |
| 4 | Look at the four questions in Figure 7. Which would you actually use at work? Is any of them unclear or unnecessary? |
| 1 | In one sentence, what is this story's main message? |
| 1 | What would you remove from the story, and what would you add? |
| 1 | How clear was the story overall, from 1 to 5? |

**What I'll record:** plan choice and confidence after Figure 1, after Figure 2 and for each version in Figure 6; whether they think the table is "fine" after Figure 2; the version they'd ship and the one that makes them want to act; sentences they'd keep or cut; where they paused or misread a chart; direct quotes; their one-sentence summary; clarity ratings.

---

## 5. Persona walkthrough (simulated interviews)

> **Note on method:** these are **not real interviews**. P1–P3 are personas based on the target audience, and the responses below are my own predictions of how each might react, written by walking each persona through the interview script in Section 4. They are not quotes from real people. I used this exercise to find likely problems in the drafts; testing the final story with real readers is listed as future work in [Part III](final-project-part-three#final-thoughts).

### Personas

Three representative audience personas were used in a simulated interview exercise to explore potential reactions to the initial storyboard and seven draft visualizations.

| Persona | Background | Age range |
|---|---|---|
| P1 | Graduate student in Information Systems Management | 22–25 |
| P2 | Graduate student with UX and HCI training | 23–26 |
| P3 | Early-career product manager | 25–30 |

### Simulated responses

| Question from the script | P1 | P2 | P3 |
|---|---|---|---|
| Which plan would you choose based on Figure 1? | Plan A, because I rarely visit doctors and prefer a lower monthly premium. | Plan B, because the lower deductible makes me feel more secure. | Plan A, but I would need more information about my annual expenses. |
| Initial decision confidence (1–5) | 3 | 2 | 3 |
| Does Figure 2 change your decision? | I would still choose Plan A, but now I understand when Plan B becomes cheaper. | Possibly. I did not realize that paying a higher premium could cost me more overall. | The chart helps, but I want to enter my own estimated medical spending. |
| Is the original comparison table sufficient? | No. I would have to calculate everything myself. | No. It assumes that users understand insurance terminology. | It provides the necessary information but requires too much effort from users. |
| What is confusing about Figure 4? | There are too many numbers in one chart. | The two groups represent different problems and should be separated. | The emergency savings comparison is interesting, but I want more context about actual financial risk. |
| Which version in Figure 6 helps you decide? | Version 2 | Version 3 | Version 2 |
| Which version makes you want to act? | Version 3 | Version 3 | Version 3 |
| Which version would you ship? | Version 3 with an interactive calculator. | Version 3 with shorter explanations and clearer visual hierarchy. | Version 3 with transparent assumptions and neutral language. |
| Is the individual-market example relevant? | Yes, although my university insurance works differently. | Yes. The same design principles apply to other complex products. | Yes. The problem is also common in financial products and subscription services. |
| What would you add? | A calculator that lets me explore different scenarios. | A clearer transition between understanding the product and wanting it. | A concrete example of how insurance protects someone financially. |
| Overall clarity (1–5) | 4 | 3 | 4 |

### Key Findings

**Finding 1: Readers need help identifying which scenario applies to them.**

The cost curves in Figure 2 explain the financial trade-off between the two plans, but applying the information to an individual situation remains difficult. The $2,633 break-even point is useful, although readers may struggle to estimate their own annual medical spending.

This suggests that the visualization should support exploration through an interactive calculator and predefined spending scenarios.

**Finding 2: Understanding and motivation are two distinct challenges.**

Version 2 is useful for comparing financial outcomes, while Version 3 provides additional context that makes the information feel more personally relevant.

However, adding explanatory sentences to a comparison page may have limited impact if readers have not yet recognized why the product matters to them.

This suggests a stronger narrative structure organized around two separate challenges: helping people understand a product and helping them recognize its value.

**Finding 3: Financial vulnerability needs more concrete examples.**

Figure 4 introduces two important problems: the financial consequences of choosing an unsuitable plan and the difficulty of covering unexpected medical expenses.

Presenting these problems together creates a relatively high information load. Younger readers may also find it difficult to relate to healthcare risks without a concrete scenario.

Separating healthcare expenses from emergency savings and introducing an unexpected hospitalization scenario can make the financial consequences easier to understand.

**Finding 4: Risk awareness alone is insufficient to communicate product value.**

Understanding the potential financial consequences of an illness does not necessarily explain how additional insurance coverage could help.

Introducing critical illness insurance as a concrete example, including its lump-sum payment mechanism, creates a clearer connection between financial vulnerability and the value of insurance.

**Finding 5: The story needs a more continuous and engaging reading experience.**

The original seven visualizations communicate several useful research findings, but the transitions between them could be stronger. The academic evidence should support the narrative at relevant moments rather than interrupt the reader's experience.

An interactive website provides greater flexibility to combine visualizations, personal exploration, research evidence, and progressive storytelling.

---

## 6. Design changes for Part III

Based on these design considerations, I turned the seven-figure storyboard into an interactive web-based data story, *Hard to Understand, Harder to Want* ([hard-to-want.vercel.app](https://hard-to-want.vercel.app/)). The final story is organized around two complementary challenges:

- **Step 1: Help people understand.** Reduce the effort required to evaluate complex insurance options.
- **Step 2: Help them want it.** Communicate the personal relevance and financial value of optional coverage.

| Original design in Part II | Revised design in Part III | Rationale |
|---|---|---|
| Static plan comparison table (Figure 1) | The plan choice is the opening question: "Which plan is cheaper? It depends on your year." | Put the reader in the user's position from the first chart. |
| Static annual cost curves (Figure 2) | Cost curves with a 100-person dot strip, plus an interactive yearly-cost calculator | Let readers see where people fall and try their own spending. |
| Separate academic research charts (Figures 3 and 5) | Research results placed next to the chart they support (e.g., 50% → 24% after the calculator) | Keep the story moving while still showing the evidence. |
| Combined chart of frequent users and emergency savings (Figure 4) | A 100-person chart of who owes over $2,000, shown with the savings statistic as a separate panel | Give each financial idea its own space. |
| Three side-by-side page versions (Figure 6) | Two steps: understand first, then want | Reduce information overload. |
| General sentences about financial risk | A concrete scenario: 1 in 25 has a hospital stay in a year, and that year costs about $9,800 | Make the risk easy to picture. |
| Abstract discussion of insurance value | How critical-illness cover pays (a cash lump sum), and enrollment before and after a decision-support guide | Connect the risk to a real product and real behavior. |
| Static scrolling storyboard | A custom website with embedded Tableau Public views | A single, continuous reading experience. |

### Final design direction

The project evolved from a series of charts about comparing insurance plans into a story about how product design shapes understanding, motivation, and decisions. The central argument is that good product communication needs both clarity and personal relevance: numbers help users evaluate their options, and context helps them see why those options matter.

The full write-up of what changed and why is in [Final Project Part III](final-project-part-three).

---

## 7. Data, code and method

- **Data:** [data folder](data/README.md) with extracts of MEPS 2023, CMS 2026 Pennsylvania plan files and FINRA NFCS 2024, a data dictionary, and the published research figures used in Figures 3 and 5.
- **Code:** [`analysis/fig_plan_pair.py`](analysis/fig_plan_pair.py) (Plans A and B), [`analysis/fig3_fig4.py`](analysis/fig3_fig4.py) (Figure 4), [`analysis/make_part2_figures.py`](analysis/make_part2_figures.py) (charts) and [`analysis/make_storyboard.py`](analysis/make_storyboard.py) (storyboard).
- **Cost model (simplified):** yearly total = 12 months of premium + out-of-pocket cost, where out-of-pocket cost is the medical bill up to the deductible, then the coinsurance share, capped at the out-of-pocket maximum. Copays, separate drug deductibles and network differences are not yet included, and each person's total medical spending in MEPS stands in for the bill their plan would see. These will be refined for Part III.
- **Figure 5 note:** the 50% and 24% figures are stated in the paper; "about 35%" for the expected-cost condition is derived from the reported treatment effect.

**AI acknowledgement:** I used ChatGPT and Claude to help scope the project, verify data sources, write analysis code, draft the charts and storyboard, and edit this page. I reviewed the outputs and checked each number on the charts against the data.

[Back to portfolio](README) | [Part I](final-project-part-one) | [Part III](final-project-part-three) | [Back to top](#final-project-part-ii-what-should-we-show)
