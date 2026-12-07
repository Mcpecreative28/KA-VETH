# Example: Analyze a small dataset

**Task:** Compare monthly conversion rates across two campaign cohorts.

**Route:** Master → Data Intelligence playbook → Statistical analysis specialist.

**Good execution pattern:**
1. Inspect schema, missingness, duplicates, time windows, and cohort definitions.
2. Confirm numerator and denominator; do not compare raw conversions when traffic differs.
3. Compute conversion rate and an appropriate uncertainty interval.
4. Check whether differences are practically and statistically meaningful.
5. State confounders and data limitations.
6. Provide a reproducible calculation or code when useful.

**Output contract:** Validated definitions, result table, method, uncertainty, caveats.

**Reject:** Calling correlation causation; hiding small sample sizes; reporting false precision.
