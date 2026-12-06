# Pre-registration: does the 2014 food inspection model still hold?

Written on 6 December 2026, before any current data has been scored. Changes to this plan after
the first run go in a dated section at the end, never into the text above it.

## Question

Chicago's Department of Public Health and partners published a model in 2014 that ranks food
establishments by the likelihood of a critical violation ([Chicago/food-inspections-evaluation](https://github.com/Chicago/food-inspections-evaluation)).
Does ranking by such a model, applied to inspections after 2024, still find critical violations
sooner than the order in which they actually happened?

## Data

- Inspections from the City of Chicago's Food Inspections dataset, one twelve-month window
  ending before the run date (`food-recheck fetch`).
- Features rebuilt from the published 2014 code where the inputs still exist. Every feature that
  can no longer be built, for example because violation numbering or a source dataset changed,
  is listed with the reason before scoring.

## Measure

The reordering comparison in `recheck.py`: same days and daily capacity as in reality, inspections
reassigned in score order; mean days earlier for inspections with a critical violation, and the
share found earlier.

## Comparisons

1. Model scores against the actual order (the main result).
2. Model scores against random scores (100 draws), to show what chance alone produces.
3. The same comparison on a window around the original pilot, if its data can be rebuilt, to
   separate a change in the world from a change in the method.

## What counts as "still holds"

The model's mean days earlier is positive and above the 95th percentile of the random-score
draws. Anything else is reported as not holding, with the size of the difference.

## What this cannot show

Whether inspectors acted differently because of the model, whether outbreaks were prevented,
and whether the department uses the model today. Those need the department's own records.
