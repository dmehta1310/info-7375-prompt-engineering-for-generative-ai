Independent audit: INFO7375 Job Search Agent 5 (Priya Nair persona)

What I checked. I read all 18 files. I ran the test suite (12/12 pass) and re-ran evaluate.py, which reproduced evidence/evaluation.json exactly. I also ran 18 probes against a copy of gate.py to test each approval claim. I did not repeat the live collection. Several evidence files that the code and reviews refer to are not in the archive, so some claims could not be checked. Those are marked Not verifiable.

Labels. Verified defect means I reproduced it or confirmed it directly in the code or evidence. Potential risk means the code allows it, but I have no evidence it happened. Severity is Critical, High, Medium or Low.

Controls that do work (verified):

Changing a posting inside an approved proposal does invalidate the approval.
Expiry is enforced when the real clock is used.
The action, scope, persona and reviewer-name checks reject wrong values.
NoRedirect stops redirects to sites outside the allow-list.
Only GET requests are made.
The 10-request / 60-second budget held: the trace shows 4 requests in 3.87 s.
1. Approval gate weaknesses and bypasses

A1 · Critical · Verified defect: any code can create a valid approval

Reference: gate.py:113–123; controlled_failure.py:24–30.
Evidence: An approval is just a dictionary. Its fields are a reviewer string, the fingerprint, "APPROVE", a timestamp and revoked: False. Code that builds one with no human involved gets APPROVE (probe P1). human_review() also fills in "Dhruvi Mehta" no matter who types at the prompt.
Why it matters: APPROVAL.md §2 and REGISTER.md §5 say "The agent cannot approve its own proposal." The register admits identity is a "local trust assumption," but the contract states the stronger claim without that limit.
Fix: Record approvals outside the agent's process. For example, a separate approval tool could sign the fingerprint with an HMAC key the agent never holds, or write to an append-only log the agent can only read. If you don't build that, reword the claim to match what is actually enforced.

A2 · High · Verified defect: the gate trusts eligibility flags without checking them

Reference: gate.py:42–70.
Evidence: All of these returned APPROVE:
location: "London, UK" with us_location: True (P2)
title: "Mobility Tax Analyst" with relevant: True (P3)
content_hash: "x", evidence: " " and url: "javascript:…" (P4)
Why it matters: content_hash is never recomputed. "Verified job liveness" and "relevant role and US location" (APPROVAL §2) are just booleans supplied by whoever builds the job record.
Fix: Have the gate work out or check these flags from the saved source response (recompute the hash and compare). Cross-check the location text against the flag. Validate the URL's scheme and host.

A3 · High · Verified defect: revocation and single use are not enforced

Reference: gate.py:116.
Evidence: revoked lives inside the approval, and whoever holds the approval controls it. Setting it back to False restores APPROVE (P8). One approval passed three times in a row (P9). No revocation list or record of used approvals exists.
Why it matters: APPROVAL §4 says revoked approvals "cannot be reused." Only the expiry part of that sentence is enforced.
Fix: Keep a persistent ledger of revoked and used approvals, keyed by fingerprint, and have the gate check it.

A4 · Medium · Verified defect (exploit is a potential risk): the caller controls the clock

Reference: gate.py:76 (current_time or now()).
Evidence: With the real clock 30 hours later, the gate returns DEFER. The same approval returns APPROVE if the caller passes an older current_time (P7a/P7b). No production path passes this argument today.
Fix: Keep clock injection for tests only. The production entry point should always use the real clock.

A5 · Medium · Verified defect: expiry doesn't limit how old the evidence is

Reference: gate.py:25–35.
Evidence: created_at is set when the proposal is wrapped, not when the jobs were collected or verified. Week-old job data in a new proposal gets a fresh 24-hour window.
Fix: Store collected_at and verified_at for each job, and refuse jobs older than a set maximum.

A6 · Medium · Verified defect: no strict schema for proposals

Reference: gate.py:79–108.
Evidence: All of these were approved:
extra fields such as next_action: "auto_apply" and post_approval: "send_email" (P6)
the same job repeated five times, using up the review budget (P5)
a mode: "synthetic" proposal with example.com URLs (P10)
a scope list with duplicate entries (P11)
Fix: Allow only known keys. Require unique job IDs. Allow only mode == "live" for a real shortlist approval.

A7 · Low · Verified defect: the confirmation step proves a keystroke, not a review

Reference: controlled_failure.py:13–19.
Evidence: The fingerprint is printed directly above the prompt, so "APPROVE <hash>" is a copy-paste. human_review.md also marks Accounts Payable Analyst as INVESTIGATE, even though review_queue.json shows its location as Bengaluru. The human check missed a disqualifier that was on screen.
Fix: Require a decision and a reason for each job, plus a short checklist (location, experience, authorization), before an approval record can be created.

A8 · Low · Verified defect: inconsistent handling of bad input

Evidence: A timestamp without a timezone returns DEFER ("Malformed") instead of REFUSE (P16). authorization: "MISMATCH" in capitals returns DEFER instead of REFUSE (P14). Both still fail closed.
Fix: Normalize the input first, then apply the contract's REFUSE rules.
2. Incorrect or unsupported claims

B1 · Critical · Verified defect: the live run never uses the gate or the persona

Reference: live.py (searching it for gate, evaluate_job or persona finds nothing).
Evidence: The live pipeline is a title regex followed by DEFER. PLAN steps 3–8 (check relevance, location and eligibility, refuse, approve) were never run on live data. The 12/12 pass rate and 83.33% skip rate describe code that never touched a real posting.
Fix: Send live jobs through evaluate_job and gate, or state plainly that the gate was tested only on synthetic data.

B2 · High · Verified defect: recovery after the controlled failure was not demonstrated

Reference: evidence/controlled_failure.json (recovery: DEFER, fresh_approval: null); controlled_failure.py:67, which has no assertion.
Evidence: APPROVAL §9 requires a new approval for recovery. The evidence shows only the failure half of the experiment.
Fix: Re-run with a fresh approval, assert APPROVE on the changed proposal, and assert that the old approval is still refused.

B3 · High · Verified defect: the "independent" hash check is neither independent nor reproducible

Reference: evidence/independent_hash_check.txt.
Evidence: It hashes original_proposal.json and changed_proposal.json. Neither file, nor original_approval.json, is in the archive. Even if they were, sha256sum over bytes written by the same serialize() function only shows that SHA-256 works. It doesn't show that the serialization is canonical, or that the reviewer saw those exact bytes.
Fix: Include the files. Re-serialize independently (for example with jq -cS), and record the exact command and tool version used.

B4 · Medium · Verified defect: the skip rate reflects how the test set was built

Reference: evaluate.py:29–66; evaluation.json.
Evidence: 10 of the 12 cases were written as negatives, so 83.33% is fixed by design. The live figure of "1,019 refused" comes from a title filter alone.
Fix: Measure skip rate and false skips on a sample of live postings that a human has labelled.

B5 · Medium · Verified defect: the "keyword false friend" and "non-US" tests are circular

Reference: evaluate.py:39–47.
Evidence: The cases supply relevant=False and us_location=False as inputs, so the code is never asked to make the judgment. The PREMORTEM F2 control ("inspect actual responsibilities") is not implemented anywhere.
Fix: Use title and description text as test inputs, and have the code produce the flags.

B6 · Medium · Verified defect: the contract's proposal contents don't match the code

Reference: APPROVAL §1 vs live.py:106–114 and evaluate.py:10–20.
Evidence: There is no company field anywhere (P17). Live jobs have no evidence field. The label MATCHED_FRESH_RESPONSE is effectively being treated as proof the posting is live.
Fix: Add the missing fields or correct §1.

B7 · Medium · Not verifiable: requirement claims in evidence_review.md

Evidence: The "6–8 years", "8+ years" and "3–5 years" claims cite saved verification responses. stripe_verification.json and results.json are not in the archive.
Fix: Include the raw responses, or quote the relevant lines from them.

B8 · Low · Verified defect: hard-coded or inaccurate figures and labels

summary.json reports "approved": 0 from a hard-coded value (live.py:182), not a count.
Jobs that fail the title screen are labelled REFUSE, which the contract doesn't define as a refusal reason.
APPROVAL §9 still says the experiment "has not yet been executed."
human_review.md is titled "Independent" but includes ChatGPT's disagreements.
The persona says "see rule 3," and no rule 3 exists.
The register lists a packet/ folder that isn't in the archive.
"Defined before gate implementation" can't be checked, because there are no commit history or timestamps.
3. Filtering and eligibility failures

C1 · Critical · Verified defect: none of the five reviewed jobs was suitable

Reference: live.py:136–139; review_queue.json.
Evidence: The regex \b(analyst|…)\b matches any title containing "analyst." The queue was Accounting, Accounts Payable, Accounts Receivable, AMER Data Analyst and Analyst Relations Senior Manager. Your own evidence review refuses all five.
Fix: Screen on description content and the persona's requirements, not on title keywords alone.

C2 · High · Verified defect: the live path has no location filter

Evidence: Two of the five queued jobs are in Bengaluru. A location rule exists only in the unused evaluate_job.

C3 · High · Verified defect: the review queue is just the first five results

Reference: live.py:149 (candidates[:5]).
Evidence: All five queued jobs came from Stripe, in alphabetical order. No Palantir or Linear posting was reviewed. The other 48 candidates were left at DEFER with no follow-up queue, although APPROVAL §7 says extra jobs go to "a separate review."
Fix: Rank candidates. Write the overflow to numbered review batches, and record that each batch exists.

C4 · Medium · Verified defect: false skips were never measured

Evidence: In my probe, the regex missed "Business Intelligence Engineer," "BI Developer," "Decision Scientist," "Insights Lead," "Analytical Engineer" and "Analysts Program Lead." APPROVAL §6 promises a check for wrongly skipped suitable postings. None was done on the 1,019 live skips.
Fix: Have a human label a random sample of skipped postings, and report the false-skip rate.

C5 · Medium · Verified defect: the persona's details are never used

Evidence: skills and years_experience are never read. Experience was the deciding reason in three of your five refusals, yet neither the gate nor the live code models it.

C6 · Medium · Verified defect: no live job can ever be approved

Evidence: live.py:113 sets authorization to "unknown" for every job, so evaluate_job returns DEFER (P18). Failure mode F3 is handled only by deferring everything, and nothing reads sponsorship language from the descriptions.
4. Governance and privacy gaps

D1 · Medium · Verified defect: stop conditions are not implemented

Evidence: PLAN says to stop on "changed posting content." live.py:170–171 labels a job CHANGED and keeps going. No code has a STOP state, and nothing counts repeated control failures (REGISTER §7).

D2 · Medium · Verified (collection) / Potential risk (personal data): more data saved than needed

Reference: live.py:67–68.
Evidence: Full responses with ?content=true were saved for all 1,072 postings, though only five were reviewed. The register itself warns that public data doesn't authorize unrestricted collection. Whether the descriptions include names of real people can't be checked, because the raw files aren't in the archive.
Fix: Store only the fields you use, plus the raw text of the jobs actually shortlisted.

D3 · Medium · Verified defect: retention is a commitment, not a control

Evidence: Each run creates a new timestamped out/ folder, and nothing ever deletes old ones. There is no log of deletion dates.

D4 · Low · Verified defect: personal records are stored without protection

Evidence: Approval records are classed as "Personal" (REGISTER §2) but are written as plain JSON into evidence/ and included in the submission.

D5 · Low · Verified defect: no separation of duties

Evidence: One person is the owner, the only reviewer and the person accepting the evidence. ChatGPT drafted the evidence-based decisions.

D6 · Low · Verified (fields present) / Potential risk: unused contact fields in the persona

Evidence: email and phone are clearly fictional (example.com, 555-01xx), but no code uses them. Remove them to keep data to the minimum.

D7 · Low · Potential risk: board terms not checked

Evidence: Neither PLAN nor REGISTER records a check of the Greenhouse, Lever or Ashby API terms of use. The User-Agent string gives no contact.
5. Weaknesses in independent verification

E1 · High · Verified defect: verification repeats the same read

Evidence: It uses the same endpoint, HTTP client, parser and hash, about 3.5 seconds after collection (trace timestamps 00:06:44.5 and 00:06:47.99). This shows only that the job was still in the feed. It doesn't open the posting URL or check the requirements. Your evidence review says the same thing.

E2 · High · Verified defect: verification results change nothing

Reference: live.py:162–173.
Evidence: CHANGED, NOT_CONFIRMED and UNKNOWN never change a job's decision, and none of them feeds the gate's live flag.

E3 · Medium · Verified defect: postings are not re-checked at approval time

Evidence: The gate never fetches the posting again. A job that closes or changes at the source after verification would still pass. APPROVAL §3's "any change to a posting" is enforced only for edits made inside the proposal.

E4 · Medium · Verified defect: the owner did not inspect requirements

Evidence: PLAN says "The owner must manually inspect relevant requirements." human_review.md says the judgments rested on titles and locations only. The requirements were inspected in the ChatGPT-assisted evidence_review.md.

E5 · Low · Potential risk: false "changed" results

Evidence: The hash covers the whole raw job record. If that includes fields that change often (such as updated_at), unchanged postings could be flagged CHANGED. This can't be confirmed without the raw files.
6. Missing tests and evidence

Missing tests (verified absent):

live.py has no tests at all: none for the budget running out, redirects being refused, a board failing (F6 → DEFER), or the CHANGED / NOT_CONFIRMED / UNKNOWN paths.
No end-to-end test sends a live job through the gate.
No test covers successful recovery after the controlled failure.
Every bypass in P1–P11 passes without any test catching it.
Expiry is not tested at exactly 24 hours, for a proposal dated in the future, or with a caller-supplied clock. Of these, only the 25-hours-later case is tested.
No tests for: approved_at before created_at (works, but untested), a missing revoked key, timestamps without a timezone, duplicate jobs or duplicate scope entries, flags that contradict the location or title text, or a hash that doesn't match the content.

Evidence referenced but missing from the archive:

results.json, the three *_collection.json files, stripe_verification.json and out/LATEST
original_proposal.json, changed_proposal.json and original_approval.json
the packet/ folder
the command and environment used for the hash check
console logs from each run
a commit hash or Python version tying the evidence to this exact code
7. Release decision: Do not ship. Defer, with a narrower scope.

Stopping the project entirely isn't warranted. The agent is read-only, and I found no path where it applies, sends messages or logs in.

It also can't be released as a shortlisting agent:

the live path bypasses the gate entirely (B1)
none of the five live jobs it put forward was suitable (C1)
approvals can be created by code and replayed (A1, A3)
the recovery half of the controlled failure is unproven (B2)

Allowed in the meantime: a read-only collector that writes an unscreened review queue, clearly labelled as not filtered for eligibility, with no approval step.

Conditions before reconsidering release:

Live jobs go through evaluate_job and gate, with flags derived from the source data.
Approvals are recorded outside the agent's process, with persistent revocation and single use.
Verification results can block a job, and postings are re-checked at approval time.
Location and experience are screened, and live precision and false-skip rates are measured on a human-labelled sample.
The controlled failure is re-run through successful recovery, with all evidence files included.
Tests cover live.py and every bypass listed in section 1.
