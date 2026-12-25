# P01 · Itemized café costs

**v0.2 requirements baseline** · [Working calculator](README.md) · [Baseline tests](test_simulator.py)

## Decision and users

A café owner needs the minimum monthly sales volume that protects a profit target after a price change. A kitchen manager knows batch costs and usable portions. A bookkeeper knows the recurring overhead. These are proposed roles for an illustrative case. No customer interviews or field results are claimed.

The current tool accepts a single cost per meal. If that estimate hides an error, every price comparison inherits it. The proposed release will show how the estimate was built.

```mermaid
flowchart TD
    A[Choose flat cost or itemized inputs] --> B{Complete and consistent?}
    B -->|No| C[Identify the field and request correction]
    B -->|Yes| D[Allocate batch cost across usable portions]
    D --> E[Add per-meal costs and total monthly overhead separately]
    E --> F[Compare contribution and monthly profit by price]
    F --> G[Show break-even and target volumes or explain why unreachable]
```

## Acceptance criteria

All amounts below are illustrative rupees. B denotes existing behaviour and R denotes proposed scope.

| ID | User requirement | Observable check |
|---|---|---|
| B1 | Keep the current flat-cost CLI usable | At ₹250, cost ₹150, fixed ₹100,000 and 1,200 sales, contribution is ₹100, break-even 1,000 and profit ₹20,000. |
| B2 | Distinguish break-even from preserving profit | At ₹260, break-even is 910. A ₹20,000 goal requires 1,091 sales. Verify 1,090 misses it. |
| R1 | Enter named batch costs and usable yield | Ingredients ₹1,200 and batch fuel ₹100 for 10 meals allocate ₹130 per meal. Zero or fractional yield fails with a field-specific error. |
| R2 | Add named per-meal costs once | Packaging ₹20 yields ₹150 total variable cost. The breakdown reconciles with the total. |
| R3 | Keep monthly overhead separate | Rent ₹70,000 and salaries ₹30,000 sum to ₹100,000. Changing volume leaves this total unchanged. |
| R4 | Compare prices using either input mode | Itemized and flat inputs reproduce B1 and B2. Reject a user-supplied flat amount combined with itemized inputs. Defaults must not trigger a conflict. |
| R5 | Explain infeasible targets | At a price of ₹150 with ₹150 unit cost and positive overhead, show unreachable. A zero required amount needs zero sales. |
| R6 | Preserve precision when allocating costs | Accepted policy: ₹100 across three portions totals ₹100 for three sales. Use exact ratios for thresholds and round only displayed amounts. Flag any displayed rounding difference. |

## Quality and scope

- **N1 · Reliability.** Keep all eight baseline tests green. Add automated checks for R1–R6, including a one-sale boundary on both sides of each positive target.
- **N2 · Usability.** Reject negative amounts, malformed money and missing yield before producing a comparison. Identify the offending input and expected unit. A user should be able to reconcile every subtotal.
- **N3 · Privacy and reproducibility.** Run locally with synthetic examples, no external services and no saved business records. Same inputs produce the same results.

One product, one currency with two decimal places and one month per calculation. Assume constant unit costs and proportional allocation over usable output. Whole-batch purchasing constraints, unsold stock, taxes, price elasticity, multiple products and forecasts remain outside this release.

## Evidence and scope decisions

The current CLI and its tests establish B1–B2. A local rerun passed eight tests. At 1,090 and 1,091 sales the observed profits were ₹19,900 and ₹20,010. R1–R6 define the intended release and await implementation.

For a pilot, measure time to prepare a comparison, number of corrected cost entries and whether an owner can independently reproduce the result. Establish a manual baseline before claiming time savings.

Use usable portions after waste. Classify labour by its actual basis (batch, per meal or monthly) and count each expense once. Preserve exact allocations through computation and round only displayed amounts. See the [technical feasibility study](feasibility.md).
