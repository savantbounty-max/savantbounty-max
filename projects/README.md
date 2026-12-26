# Business automation and AI projects

[Shivam Prasad](https://github.com/savantbounty-max) · [Professional case studies](https://business-ai-portfolio.vercel.app/)

The roadmap covers **17 paths — two foundational builds (F01–F02) and 15 business products (P01–P15)**. Each product starts with a decision and a way to check the answer.

**Available now** · [P01 — Business Profitability Simulator](profitability/README.md) is a Python command-line tool.

[Run the café example](profitability/README.md#run-the-comparison) · [Read the code](profitability/simulator.py) · [Inspect the eight tests](profitability/test_simulator.py)

**Planned** · P02–P15 are project briefs. The checks listed for them describe how I would evaluate each build.

## Current product decision

How many meals must a café sell after a price increase to preserve its monthly profit? In this illustrative case, each meal costs ₹150 to prepare and monthly overhead is ₹100,000.

| Price per meal | Meals to break even | Meals to earn at least ₹20,000 |
| ---: | ---: | ---: |
| ₹250 | 1,000 | 1,200 |
| ₹260 | 910 | 1,091 |

At ₹260, the café can sell **109 fewer meals** and still reach its target. The calculator gives a sales threshold. P02 would estimate the chance of falling below it.

- **v0.1 · Available.** The calculator takes one variable cost per meal and a separate monthly overhead amount.
- **v0.2 · Under review.** The [requirements](profitability/requirements.md) define how to calculate a meal’s cost from batch expenses, usable portions and per-meal extras. The [technical feasibility study](profitability/feasibility.md) shows why rounding too early can change the answer. The method awaits approval and itemized inputs are not yet available.

## Two foundational builds

| Build | Core idea | Proposed direction |
| --- | --- | --- |
| F01 · Bagels | Deduce a hidden number from clues | Deduction engine with adaptive hints |
| F02 · Dice Roller | Simulate random outcomes | Probability simulation service |

## Python and automation

| Project | Decision | How to check it |
| --- | --- | --- |
| [P01 · Business Profitability Simulator](profitability/README.md) | How much volume can a café lose after raising prices? | [Check the profit at 1,090 and 1,091 sales](profitability/test_simulator.py) |
| P02 · Business Risk Simulator | How often would uncertain demand put profit below target? | Seeded Monte Carlo runs checked against a known distribution |
| P03 · Document Automation Engine | Which files can be classified and moved safely? | Dry-run manifest, duplicate checks and a tested undo operation |

## Digital transformation and software engineering

| Project | Decision | How to check it |
| --- | --- | --- |
| P04 · Process Intelligence Platform | Where do approvals stall? | Event-log analysis separating queue time from processing time |
| P05 · Resource Optimization Engine | How should exam seats and staff be allocated across centres? | Feasible schedules compared with a manual baseline on synthetic cases |
| P06 · SME Operations Platform | Can a venue accept two concurrent booking requests? | Simultaneous requests for the same slot, with exactly one confirmed booking |

## Machine learning and product analytics

| Project | Decision | How to check it |
| --- | --- | --- |
| P07 · Customer Intelligence Platform | Which customers should receive limited retention outreach? | Precision at a fixed outreach budget against a simple recency rule |
| P08 · Demand Forecasting and Inventory Optimization | When should a store reorder? | Historical backtests against a seasonal baseline, including stockouts and holding costs |
| P09 · Product Experimentation Platform | Does an AI feature improve task completion enough to cover its cost? | Experiment design, uncertainty intervals and cost per successful task |

## AI products and enterprise integration

| Project | Decision | How to check it |
| --- | --- | --- |
| P10 · Enterprise Knowledge AI | Can employees verify an answer against its source? | Citation accuracy and abstention on unanswerable questions |
| P11 · AI Business Transformation Consultant | Which process improvement deserves a pilot? | Evidence-linked recommendations with independently checked cost estimates |
| P12 · Agentic Business Operations Platform | Which actions should require human approval? | Permission tests, audit logs and recovery after failed actions |

## Planned flagship projects

| Project | Focus |
| --- | --- |
| P13 · RetailOps AI | Retail operations |
| P14 · ProjectOps AI | Project delivery and performance |
| P15 · GovernAI | AI governance and evidence review |

## Publishing approach

I use **Build–Learn–Validate** to connect a working example to a test. In P01, the café sells whole meals, so the calculator rounds the sales target up. The test checks both sides of that threshold. At ₹260 per meal, 1,090 sales earn ₹19,900 and 1,091 earn ₹20,010.

The roadmap defines **seven maturity levels** from prototype to production. Each release goes through **16 independent stages** from requirements to monitoring. I publish runnable examples with their tests, assumptions and limitations. Examples use synthetic or explicitly authorized data.
