# 06 · Premortem (written 2026-12-17, before any code)
Dhruvi Mehta

*How this was written: Claude asked me two questions with context from my earlier work. The prediction and the choice of checks are mine. Claude explained what "independent" means (the check must get its answer a different way than the thing it checks), and I agreed; the reason below is in my words, with grammar fixed only.*

## The failure I expect
"Stripe" doesn't match "STRIPE INC," so the agent says there's no sponsorship record for a company that actually sponsors. It hurts the student who is trying to apply for the job.

## What should catch it
I'll use all three checks:
1. **A list I make by hand** of company names and how they appear in the sponsor CSV (e.g. Stripe → STRIPE INC), including the 4 name variants from my film's pass mark.
2. **My own eyes:** I search the CSV myself for the company and compare it with what the agent said.
3. **A count check:** if the agent says "no record" for a company my hand-made list says is in the data, it gets flagged.

My hand-made list catches the mistake because there are discrepancies: when the code and my list disagree, that shows the mistake, and otherwise the student will have to face the consequences.

## How I'll trigger it on purpose
Run the agent's sponsorship lookup with the old exact-match rule on "Stripe," and show the hand-made list disagreeing with it.
