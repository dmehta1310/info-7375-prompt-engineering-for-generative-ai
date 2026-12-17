# 01 · Brief: Ghost-Job Trust Radar (final project)
Dhruvi Mehta · INFO7375 · written 2026-12-17

*How this was written: Claude asked me one question at a time and gave context from my earlier work. The answers are mine; Claude only fixed grammar and layout. The one line marked "Record from JS3" is a fact from my own earlier results.*

## The need
This helps a person who is looking for a job, especially an international student on CPT, but does not have much time, and isn't sure if a job posting is valid or not. They would know if the job posting is filled or not, so they don't waste their time and energy. It is hard for them to tell because not all postings say when the job has been filled. If we give them that, I think it would help them.

## Owner and affected people
The owner is the person who runs the agent; they can decide what it does and stop it. It will help the job seeker, an international student on CPT. If a company shows no sponsorship record, the student doesn't waste time going forward with the application. But if the tool is wrong and says there's no sponsorship record when the company actually sponsors, the student loses a good opportunity; they could have been one of the people who got a job at that company. The officers and directors named in the CSV (the sponsor data) can also be affected, so the agent will only read the sponsorship numbers, and their names will stay out of the reports.

## What success looks like
I would keep the pass marks from my film: 10 out of 10 postings checked correctly for liveness, all 4 name variants of a company found correctly for sponsorship, and 9 out of 10 agreeing with my own judgment. I wouldn't change or add anything. The result I would personally trust most is all four name variants of a company being found correctly.

## What it is NOT for
The decision to apply or not belongs to the student. The agent should never apply to a job on its own, never email or message a recruiter, and never give legal or immigration advice. It can tell the student which jobs to skip, but only when it can show the evidence; if it can't show the evidence, it shouldn't tell the student whether to skip the job.

## When it would be inappropriate to use
If someone trusted the agent's answer too much, that would be a problem, because it's not possible to be 100% correct all the time. There can be discrepancies, and the person who trusted the agent would be the one to bear the consequences. In situations where we know for certain, the answer can be used. But where the agent isn't sure, for example when there are two companies with the same name, the agent should tell the student to get advice from a legal or international student advisor, because it isn't sure yet. That's the time to check with a real person before going ahead with the application, so the student isn't affected.

## Name matching (my rule)
Some endings like INC are just legal labels and can be ignored. The first name of the company definitely has to match. If the agent is unsure whether it's the actual company that sponsors, because there can be many similar labels, it should say that it is unsure. If only the first word matches (for example "Linear" and "LINEAR DIMENSIONS SEMICONDUCTOR INC"), the agent says it is unsure and the student should check with a real person.

## What changed since my October pitch
In my October pitch, the tool checked one posting at a time, but now it checks 1,082 real postings from three different boards. The data was made up in October, but now there are real postings from Stripe, Palantir, and Linear. Liveness was typed in by hand in October, but now it's checked for real; five postings came back 404, meaning they were gone. I dropped the SOC-code "fit signal" because I wasn't sure it would be accurate. The title and location filter was good enough for this project, because those were the two things I was targeting. *(Record from JS3: the filter agreed with my own labels on 31 of 35 held-out jobs.)*
