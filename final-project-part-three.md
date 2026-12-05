| [Home](README) | [Data Viz Examples](dataviz-examples) | [Critique by Design](critique-by-design) | [Final Project I](final-project-part-one) | [Final Project II](final-project-part-two) | [Final Project III](final-project-part-three) |

# Final Project Part III: Hard to Understand, Harder to Want

**On this page:** [The final data story](#the-final-data-story) | [Changes since Part II](#changes-made-since-part-ii) | [Audience](#the-audience) | [Design decisions](#final-design-decisions) | [References](#references) | [AI acknowledgements](#ai-acknowledgements) | [Final thoughts](#final-thoughts)

# The final data story

**[Hard to Understand, Harder to Want → hard-to-want.vercel.app](https://hard-to-want.vercel.app/)**

A short, interactive story about selling a complex product, using health insurance for people in their 20s as the case. Its argument: selling something hard to understand takes two steps. **First help people understand it** (show them their own number), **then help them want it** (show how it helps them).

| Part of the project | Link |
| --- | --- |
| Final data story (website) | [hard-to-want.vercel.app](https://hard-to-want.vercel.app/) |
| Interactive charts (Tableau Public) | [Which plan is cheaper?](https://public.tableau.com/views/HardtoWant-InsuranceCharts/WhichplanischeaperItdependsonyouryear) · [34 of 100 owe over $2,000](https://public.tableau.com/views/HardtoWant-InsuranceCharts/Pickthecheaperplanand34of100oweover2000) · [The costly years are rare](https://public.tableau.com/views/HardtoWant-InsuranceCharts/Thecostlyyearsareraresoitfeelslikenotme) · [Explain it, and more people buy it](https://public.tableau.com/views/HardtoWant-InsuranceCharts/Explainitandmorepeopleactuallybuyit) |
| Data, code and website source | [GitHub repository](https://github.com/qianyul2-ship-it/amy-liu-portfolio) (`data/`, `analysis/`, `story/`) |
| Earlier stages | [Part I: proposal and sketches](final-project-part-one) · [Part II: storyboard, drafts and research plan](final-project-part-two) |

The story has four charts and one calculator:

| | Chart | Message |
| --- | --- | --- |
| Step 1 | ![Two-plan cost chart](story/img/chart1_which_plan.svg) | **Which plan is cheaper? It depends on your year.** Plan A is cheaper for 70 of 100 people in their 20s, Plan B for 30. A calculator then lets readers try their own medical bills, and the next line shows why that helps: wrong choices fall from 50% to 24% when people see their yearly cost. |
| Step 2 | ![100-person chart](story/img/chart2_the_gap.svg) | **Pick the cheaper plan, and 34 of 100 still owe over $2,000**, while about 1 in 2 adults under 35 couldn't come up with $2,000 within a month. That gap is what optional cover is for. |
| | ![Bubble chart of kinds of years](story/img/chart3_rare_costly.svg) | **Why people skip it: the costly years feel rare.** Only 1 in 25 has a hospital stay in a year, but that year costs about $9,800. |
| | ![Before and after enrollment bars](story/img/chart4_explain_it.svg) | **Explain it, and more people enroll.** Only 35% know a critical-illness payout can be spent on anything; with a guide that showed their own risk, enrollment rose from 37% to 56% (critical illness) and 36% to 55% (accident). |

Each chart opens as an embedded Tableau Public view, with a switch to the annotated static version.

# Changes made since Part II

**From "numbers vs. words" to "understand, then want."** Part II asked whether a comparison page needs numbers, words, or both, and planned seven figures to test it. While turning the storyboard into a story, I realized the seven figures answered two different questions: *how do I help people pick the right plan?* and *why don't people buy cover that would protect them?* I split the story into those two steps (see the [persona walkthrough in Part II](final-project-part-two#5-persona-walkthrough-simulated-interviews)). Step 1 keeps the strongest evidence from Part II (the cost curves and the 50% → 24% experiment). Step 2 is new: it moves from the main health plan to optional cover (critical-illness, hospital and accident insurance), which is the product people find hardest to *want*.

**Fewer charts, one point each.** I cut the plan table, the research icon array, the "who needs what" panel, the three page mockups and the four-question checklist (Part II Figures 1, 3, 4, 6, 7). Each made a fair point, but together they read like a list of findings. The final story has four charts, and each headline states its one takeaway in two lines.

**Interaction where it does work.** Part II's cost curves showed the break-even point, but readers still had to guess where they fell. The final story adds a 100-person dot strip under the curves (so "70 of 100" is visible, not just stated) and a calculator with presets (no care, typical, top 25%, bad year).

**New data for Step 2.** I added the share of people who would still owe more than $2,000 on the cheaper plan (MEPS 2023 with the plan rules), how often hospital years happen and what they cost (MEPS 2023), how few people understand how critical-illness cover pays (LIMRA 2018), and real 2026 enrollment before and after a decision-support guide (Benefitfocus). Every number on the site comes from a cited source; nothing is estimated by hand.

**Medium.** Part I proposed a GitHub page with Tableau; Part II considered Shorthand. I built the final story as a custom website, deployed on Vercel, with the four charts embedded from Tableau Public. A custom page let me build the calculator and keep the layout consistent across the charts, while Tableau Public provides the interactive, inspectable versions.

**A one-minute talk.** For the in-class presentation I cut the story to three slides (the two-plan chart, the "costly years are rare" chart and the enrollment chart) with one sentence per step.

# The audience

The audience is **people who design or sell products that are hard to understand**: product managers, designers and analysts, including classmates heading into those roles. In Part II I narrowed the audience to this group because the plan numbers would not carry over to students on university or employer plans, but the *design problem* does: any product with many terms and an uncertain payoff (insurance, financial products, subscriptions) faces it.

To narrow the focus I used three personas from this audience (an MISM student, a student with UX/HCI training and an early-career PM) and walked each through my interview script ([Part II, Section 5](final-project-part-two#5-persona-walkthrough-simulated-interviews)). These were simulated, not real interviews, but they pointed to the main changes: readers need help placing themselves on the cost curve (hence the calculator and presets), Figure 4 packed two problems into one chart (now split), financial risk needed a concrete scenario (the hospital-stay chart), and understanding a product is a different job from wanting it (the two-step structure).

Adjustments for this audience:

- **The reader plays the user first.** The first chart asks the question a user faces ("which plan is cheaper?") before any design advice, so readers feel the problem they are being asked to solve.
- **People in their 20s as the case.** The data is limited to ages 22–30, which matches the classmates reading it and makes the "that won't happen to me" bias easy to recognize in oneself.
- **A transferable takeaway.** The story ends with two lines a product person can reuse: show people their number, then show them how it helps. Clarity gets people to the right answer; relevance gets them to act.
- **Plain language.** "Your yearly cost" instead of "expected out-of-pocket exposure"; one big number per chart.

# Final design decisions

- **One number per chart, in the headline.** Each headline is two lines: the setup in blue, the finding in dark ink. The same number appears large in the chart (70 of 100, 34 of 100, 1 in 25, 37% → 56%), so a skimming reader still gets the point.
- **Color carries one meaning.** A single blue (#1677FF) marks the group the sentence is about; everything else is dark gray or light gray. I removed an orange accent from earlier drafts so blue always means "look here."
- **Light, simple layout.** Earlier versions tried a dark editorial style and a busier, more decorative one. Both drew attention away from the charts, so the final version is light with large charts, short text and one font (Poppins).
- **Honest captions.** Where a source is limited, the caption says so: the cost model is simplified (copays ignored), and the enrollment result is company-reported and "not a controlled experiment," since people chose whether to use the guide.
- **Static and interactive versions.** The annotated static charts carry labels that the Tableau views don't (e.g., "same cost at $2,633"), so each figure has a switch between the embedded Tableau view and the static chart. On the Figure 2 Tableau view, the "34 of 100 / 1 in 2" panel stays beside the chart.
- **What I left out.** My internship work on insurance product pages inspired the topic, but I didn't use any internal data, screenshots or product comparisons; all data is public.

**What I learned.** The hardest part was not making charts but deciding what the story *is*. Part II had good evidence and no clear arc; splitting it into "understand" and "want" made it obvious which charts to cut. I also learned that a clear number is not the same as a persuasive one: knowing which plan is cheaper doesn't make anyone want protection for a year they don't expect to have, which is why Step 2 needed its own evidence.

# References

All charts were made by me from the data below. No photos, illustrations or copyrighted images are used. The same sources are listed in the "Methods & sources" section of the [final story](https://hard-to-want.vercel.app/#sources).

**Data**
- Agency for Healthcare Research and Quality. *Medical Expenditure Panel Survey, 2023 Full Year Consolidated Data File (HC-251)*. https://meps.ahrq.gov/mepsweb/data_stats/download_data_files_detail.jsp?cboPufNumber=HC-251
- Centers for Medicare & Medicaid Services. *State-Based Marketplace Public Use Files, Pennsylvania, plan year 2026* (plan attributes and rates; UPMC plans, Allegheny County, age 26). https://www.cms.gov/marketplace/resources/data/state-based-public-use-files
- FINRA Investor Education Foundation. *National Financial Capability Study, 2024 State-by-State Survey* (question J20). https://www.finrafoundation.org/nfcs-data-and-downloads

**Research and industry findings**
- Samek, A., & Sydnor, J. R. (2020). *Impact of Personalized Information on Health Insurance Plan Choice* (NBER Working Paper 28003). https://www.nber.org/papers/w28003
- LIMRA. (2018). *What Do Employees Know About Critical Illness Insurance?* https://www.limra.com/siteassets/research/research-abstracts/2018/dont-look-down-employees-understanding-of-benefits-and-risk/what-do-employees-know-about-critical-illness-insurance---infographic.pdf
- Benefitfocus. (2026). *Plan Year 2026: Integrated Decision Support*. https://www.benefitfocus.com/resources/blog/integrated-decision-support

Additional references used in Parts I and II are listed on those pages ([Part I references](final-project-part-one#references)).

**Tools and assets**
- Charts: Python (pandas) for the static versions; Tableau Public for the interactive versions.
- Font: Poppins by Indian Type Foundry, SIL Open Font License, via Google Fonts.
- Hosting: Vercel. Code and data: [GitHub](https://github.com/qianyul2-ship-it/amy-liu-portfolio).

# AI acknowledgements

I used Claude (Anthropic) throughout Part III: to check data sources and calculations, write the Python analysis and chart code, build the website and its calculator, build and publish the Tableau Public worksheets from my data files, draft and edit the talk script, and edit this write-up. In earlier parts I also used ChatGPT, as noted on those pages. I decided the story, audience, structure and which charts to keep, reviewed every output, and checked each number on the site against its source.

# Final thoughts

What worked best was cutting: the story got clearer each time I removed a chart. If I had more time, I would make the cost model fuller (copays, drug costs, network differences), add the key labels from the static charts to the Tableau views, and test the final story with people who build product pages for a living, to see whether the two-step framing changes how they design.

[Back to portfolio](README) | [Part I](final-project-part-one) | [Part II](final-project-part-two) | [Back to top](#final-project-part-iii-hard-to-understand-harder-to-want)
