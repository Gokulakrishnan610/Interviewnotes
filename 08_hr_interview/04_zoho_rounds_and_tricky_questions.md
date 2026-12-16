# 04 – Zoho Rounds and Tricky Questions

## 1. How Zoho-style hiring usually works
The exact rounds change by year, role and campus/off-campus, so **confirm with the placement cell or the recruiter**. The pattern most candidates describe:

```mermaid
flowchart LR
    R1["Round 1: written<br/>aptitude + C/Java output questions"] --> R2["Round 2: basic programming<br/>5–6 problems on a system"]
    R2 --> R3["Round 3: advanced programming<br/>build a small app (LLD)"]
    R3 --> R4["Technical interview(s)<br/>your code, projects, CS basics"]
    R4 --> R5["HR interview"]
```

| Round | What to expect | Where to prepare in these notes |
|---|---|---|
| Written | Quantitative aptitude, logical reasoning, **output prediction** (loops, pointers in C, operators, strings) | [Guess the output](../05_java/4_java_interview/11_guess_the_output.md), [Operators](../05_java/1_core_java/03_operators_and_input.md), [Bitwise](../05_java/1_core_java/07_bitwise.md) |
| Basic programming | Arrays, strings, patterns, matrices, number problems — **no built-in shortcuts** sometimes | [Core Java](../05_java/README.md), [Star patterns](../05_java/1_core_java/09_star_patterns.md), [String problems](../05_java/1_core_java/15_string_problems.md) |
| Advanced programming | A small console application in 2–3 hours: e.g. railway/flight/bus reservation, taxi booking, parking lot, library, ATM, invoice system — with clean classes | [Parking lot](../02_lld_parking_lot/README.md), [Design patterns](../06_lld_design_patterns/README.md), [OOP](../05_java/3_oops/01_class_object_constructor.md) |
| Technical | Explain your code, optimise it, OOP, DBMS, OS, your projects | [Java interview](../05_java/4_java_interview/README.md), [CS fundamentals](../07_cs_fundamentals/README.md), [03 Projects](03_project_and_internship_questions.md) |
| HR | Who you are, why Zoho, will you stay | [01](01_self_introduction.md), [02](02_hr_questions_and_answers.md), this file |

### Tips for the advanced programming round
1. **Read the whole problem first**, list the features, and build them **in order** — a working basic version beats a half-finished full one.
2. **Design classes first** (5 minutes): nouns → classes, verbs → methods. Use a clean menu loop.
3. Keep data in memory (lists/maps) unless they ask for files.
4. Handle bad input (invalid seat, no taxi free) with clear messages.
5. Each new requirement they add later should need **small** changes — that's what they're checking (Open/Closed, Strategy, Factory).
6. Name things well; they read your code.

## 2. Tricky questions for your profile (prepare these the most)

**"Your projects are mostly Python, Django and React. Why should we hire you for Java?"**
> "My strength is building systems — data modelling, APIs, concurrency, deployment — and that carries across languages. I learned Java first in `[fill in: college / when]`, and for the last few months I've been doing DSA, OOP, multithreading and low-level design in Java specifically. I've also written Kotlin for MeshTalk, which runs on the JVM. I'm confident I'll be productive in Java quickly."

Back it up: solve the coding rounds in Java, and be ready for deep Java questions (this whole site's Java section).

**"You run your own freelance work and many side projects. Will you leave us to start your own company?"**
> "Freelancing was how I learned to build for real users while studying. Now I want depth: large products, senior engineers, real scale — things I can't get alone. I'm looking for a place to grow for the long term, and Zoho's model of building products in-house is exactly what I want to be part of. I won't take outside work that conflicts with my job."

(Be truthful about your plans; also read the company's policy on outside work.)

**"You've built a lot. Is it really your work or your team's?"**
> "Both — I'm precise about it. `[System X]` I built mostly myself; on `[System Y]` I led the backend and `[name the parts]`; at Firstsource I contributed to existing products in a team. Ask me about any part, and I'll go as deep as you want."

**"You've done so many things. Which one are you the deepest in?"**
Pick **one** you can go very deep on (e.g. Django + PostgreSQL backend design, or the timetable solver) and say why.

**"Why Zoho and not a startup or an MNC with a higher package?"**
> "I want to own real product features, not be one person among thousands on a support project, and I want stability to grow deeply in one place. Zoho gives both: product ownership and long-term engineering."

**"What's a weakness in your technical skills?"**
> "Large-scale distributed systems — I've built systems for thousands of users, not millions. That's exactly the experience I want to get here."

**"What do you think about Zoho's products / have you used them?"**
Use one product for real before the interview and have one specific observation (what you liked, one thing you'd improve).

**"Where did you get stuck in this interview?"**
Be honest, and show how you'd find the answer.

## 3. When you don't know an answer
- Don't bluff. Say: **"I'm not sure, but here's how I'd think about it..."** and reason aloud.
- Or: **"I haven't used that, but I've used X, which solves a similar problem by..."**
- For coding: talk through the brute force first, then improve it. Silence is worse than a slow correct path.

## 4. Questions to ask the interviewer
Ask one or two; pick ones whose answers you actually care about.
1. "What would a new engineer on your team work on in the first three months?"
2. "How does the team decide what to build next, and how much do engineers take part in that?"
3. "What does code review and testing look like on your team?"
4. "What do the engineers who do well here have in common?"
5. "What's the biggest technical challenge your product is facing this year?"
6. "Is there anything in my background you'd like me to clarify?" (good at the end)

**Don't ask** about salary, leave or work hours in the first technical round, or things you could have read on the website.

## 5. Day-before and day-of checklist
**Day before**
- [ ] Re-read your resume line by line; be ready to explain every word on it.
- [ ] Say your 1-minute introduction aloud 3 times.
- [ ] Revise: [Java rapid fire](../05_java/4_java_interview/13_rapid_fire.md), [CS rapid fire](../07_cs_fundamentals/09_rapid_fire.md), [DBMS one page](../07_cs_fundamentals/06_dbms_quick_revision.md).
- [ ] Draw the architecture of your top 3 projects on paper.
- [ ] Prepare 2 STAR stories: one success (SIH), one failure/conflict.
- [ ] Read the company's latest news and one product page.
- [ ] Sleep properly. Tired brains fail output questions.

**Day of**
- [ ] Printed resume copies, ID card, college ID, pen, notebook.
- [ ] Online: laptop charged, camera at eye level, quiet room, stable internet, IDE ready, phone silent.
- [ ] Arrive 20 minutes early (or join 5 minutes early).
- [ ] During coding: clarify → examples → brute force → optimise → code → test with an edge case.
- [ ] Thank the interviewer at the end.

**After**
- [ ] Write down every question you were asked, especially the ones you missed. Add the answers to these notes.
