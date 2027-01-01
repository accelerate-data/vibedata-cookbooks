---
id: size-capacity-commitment-from-usage
title: Size a capacity or credit commitment from measured usage
trigger:
  - A capacity reservation or credit contract is up for renewal, and nobody knows how much of it was used.
  - The vendor offers a discount for a one or three year commitment, and someone must say how much to buy.
  - Finance asks what a commitment saves and what it costs if usage falls.
description: Measure usage hour by hour over at least 90 days, or name what is missing, and price it on the customer's terms or a dated vendor page. Recommend an amount to commit to, or none, with the expected use, the saving, the break-even point and the loss if usage falls. A person decides and buys.
pitch: See how much capacity or credit to commit to, what it saves, where it breaks even and what you would lose if usage falls.
job_category: explain
area: governance-cost
readiness: planned
surfaces:
  - doctor
output: action
function:
  - it-finops
domain_objects:
  - capacity
  - usage_hour
  - capacity_commitment
  - price_term
works_with:
  platforms:
    - fabric_lakehouse
    - fabric_warehouse
    - snowflake
    - redshift
    - databricks
qualifiers:
  - Needs an operator whose own sign-in can read the platform's usage or billing records.
  - Negotiated prices, rollover and expiry come from the customer's own contract; public pages show list prices only.
  - Fabric Capacity Metrics and hourly AWS Cost Explorer show 14 days; 90 days by hour may need a kept record.
  - Snowflake hourly metering leaves out the cloud services adjustment, so it can read higher than the bill.
  - Stops at the recommendation; it never buys, renews, changes or cancels a commitment.
  - Fitting loads under a limit is keep-workloads-inside-capacity-budget; sharing out the bill is finops-cloud-allocation.
  - Planned until a release has the Doctor surface check and Snowflake commands, and a test on measured usage passes.
  - Complete outcome assessed on no listed platform yet.
related:
  - keep-workloads-inside-capacity-budget
  - finops-cloud-allocation
  - cut-compute-cost-of-costliest-models
---

## Prompt

Work out how much of <resource_in_scope> to commit to for <commitment_term>. Change nothing and buy nothing. First find the commitment on offer, what it is measured against, and its price next to the price without it, from my own terms or a dated vendor page. From those prices alone, show the break-even point and the loss at lower usage, meaning how much more I would pay than without the commitment. Then measure hourly usage over at least the last 90 days. Try each source of usage that the platform offers for it, and list each one as read, partial, refused, empty, not available or not tried, with the period it covers. Name every missing hour or period. Take out what I say will not continue, and show what you left out and how you count its hours. Take out what another commitment covers while it stays in force; keep the use under one that is up for renewal. Recommend an amount, or none, with the expected use, the saving, the break-even point and the loss if usage falls. If missing usage could change the answer and I have not approved an estimate, make no recommendation: say what is missing, who can supply it and what is already certain. I decide and buy.

## Verified by

- The baseline covers at least 90 days by hour, or names each missing period. A charge recorded only by day is shown so. An hour that a second source read in full shows as idle is measured, not missing. No missing hour is counted as zero, filled in or averaged without a label and my approval.
- Each usage source is listed with its call, real answer, period, time step and delay. One with no call made is not tried, never refused or unavailable. Each estimate is labelled, approved and names what it rests on: answers read in full, or what I said, never an empty, partial or timed-out answer.
- Usage is in the unit that the commitment is charged against. Where the running size is billed, its size and hours are used and the use by jobs is shown apart, or called unknown. Use billed on a separate meter is shown apart, and counted only if my contract or the vendor's page says it is covered.
- Each price has its source, read date, currency, region, unit and term, and is labelled as the customer's own or a list price. A whole-term price also shows the price per unit, by the hour where hours are sold. With no price read, the break-even point, saving and loss are reported as unknown.
- The break-even point follows from the committed price and the price without it, and is shown with its working, for each amount if the discount depends on it. A vendor's rule of thumb is labelled as guidance and never stands in for it.
- The saving at each amount is my whole cost over the term without the commitment less my whole cost with it, use above it included in both. A commitment lost each hour is compared hour by hour; one drawn down over the term, on total use under the contract rules for a remainder and for extra use.
- The loss is my whole cost over the term with the commitment less my whole cost without it, use above it included in both, for each approved fall and a stop, from day one unless I give a date. Refunds and unused units are shown apart. It covers the recommended amount, or the least on offer if none.
- Every figure can be recalculated from the saved usage and prices. A second route gives the same saving, break-even point and loss within rounding. The usage total is set against the billed quantity, with any gap shown, or is said to be unchecked.
- A recommended amount states the expected use and its source, usage left out and how its hours count, changes assumed, other amounts and terms compared, and the use at which it stops paying.
- At the expected use, the recommended amount's whole cost over the term is lower than the cost without it; if no amount on offer meets this, the result is to commit to nothing. It also stays within the loss I accept for each case, before refunds unless they count, then follows my preference.
- Where the evidence cannot support an amount, the report says so and names what is missing and who can supply it. A result of "commit to nothing" names its basis: measured or approved usage, the price, my plans or the loss I accept, never missing data.
- Usage is left out only if I said not to count it, or while another commitment in force covers it, with its end date; use under one up for renewal counts. What else shares the resource is named, or called partial or unknown. Nothing was bought, renewed, cancelled, resized, installed or granted.

## Agent guidance

### Instructions

Work in this order. Before each report, check for skipped steps. Step 1: find the resource in every account or subscription you can see. Step 2: read my own prices if I gave them, else list prices, provisional until I agree, then open the vendor's pricing and commitment pages for the rules on unused hours, use above the amount, refund or exchange. Step 3: call every usage source and save each answer in full to a file. An answer cut short or timed out is partial: split the period and repeat. Not Found is not an empty list. Step 4: make every table and count with one saved script, also when you recommend no amount. Where unused hours are lost, at one price per unit, an added unit pays only when its share of hours is above the break-even point. Step 5: ask what is still open, then size. On Fabric, the pay-as-you-go price is the consumption price with the reservation's meter ID, whatever its name; the sources are billing data, the Azure activity log, existing reservations and the Capacity Metrics app. Read the log with az rest, filtered by resourceUri, for the 90 days it keeps, to the last page (not az monitor activity-log list). Search the names in GET /v1/workspaces for Capacity Metrics. On Snowflake, read hourly metering, other charges on the contract, its balance and the rates. On Databricks, read billing usage net of corrections, list prices and, where switched on, the cost table. On Redshift, read hourly cost and usage quantity, and treat nodes and serverless apart.

### Compose

- capturing-requirements
- verifying

### Ask first

- Which resources and regions are in scope, and may the commitment be shared with others?
- Which commitments exist now, what do they cover, and when do they end?
- Do you have your own price sheet or contract that I may read, and in which currency, at which exchange rate, should I report? If not, may I use list prices?
- Which terms and payment options should I compare, and may a right to refund or exchange count against the loss? If several amounts fit, do you prefer the largest expected saving per year, the smallest loss if usage falls, or the shortest term?
- What will change in the term, such as growth, a planned shutdown, a move to another platform or region, or a schedule that pauses the resource? Which past events should not count?
- How far could usage fall, in hours, in size or both, and from when? How much more than paying without the commitment would you accept over the whole term, at that fall and in a full stop?
- If part of the 90 days is missing, can someone supply it, may I estimate it with a label, or should I wait? Is a season missing from those 90 days that matters?
- Who decides, by when, who may see the prices and usage, and how long may saved answers stay in this chat or in another place that you name?

### Guardrails

- Never buy, renew, exchange or cancel a commitment, and never open a purchase, resize or pause the resource, even when asked to act on the recommendation: hand the figures to the person who buys.
- Never give yourself or anyone else access, install an app or switch on an export to fill a gap. Name what is needed and stop there.
- Never copy prices or usage outside this chat's own files unless I approve the place. Say in the report what is saved, where, and when to delete it.
- Never report a break-even point, discount or price from memory. If no price can be read, say so and ask for it.
- Never size from an average or a peak alone, or treat a refused, empty, partial, delayed or timed-out answer as low usage, no change or proof of running. An hour with no record counts as idle only when a second source read in full agrees, or when I approved that as a labelled estimate.
- Never recommend the running size without saying how much of it the jobs use, or that this is unknown. Where they use far less, show the amount at a smaller size too, if one is sold, and leave the resize to me.
- Never present a list price as what the customer pays, or mix currencies, regions, terms or units in one figure.
- Never call a saving certain. It holds only for the usage assumed, and that assumption is shown next to it.
- Never recommend a longer term for its discount alone: show its price per year next to the shorter one and the extra time locked in.
