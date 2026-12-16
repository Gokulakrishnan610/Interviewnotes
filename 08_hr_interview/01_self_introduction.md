# 01 – Self-Introduction: "Tell me about yourself"

This is the first question in almost every round. It decides what the interviewer asks next, so **put the things you want to be asked about in it**.

## 1. The structure

```mermaid
flowchart LR
    A["1. Who you are<br/>name, degree, college"] --> B["2. What you've done<br/>internships, live systems"]
    B --> C["3. Proof<br/>one result or award"]
    C --> D["4. What you're good at<br/>skills that match the job"]
    D --> E["5. Why you're here<br/>what you want next"]
```

**Rules**
- Present → past → future. Don't start with school marks or your hometown story.
- **Numbers make it real:** 10,000+ students, 50,000+ teams, 4 systems live.
- **End with the company**, so the next question is about the job, not a random detail.
- Say "I built", not "we built", only for parts you really did yourself. For team work: "I led…", "I was responsible for…".

## 2. 30-second version (for group rounds, quick HR screens)

> "Hi, I'm Gokulakrishnan, a final-year Computer Science student at Rajalakshmi Engineering College, Chennai. I build backend and full-stack systems, and four of them — the student portal, hostel, gym and food-ordering systems — are running live at my college today. I've interned as a software engineer at Firstsource and Exovance, and my team won the Smart India Hackathon 2024 at the national level. I'm looking for a role where I can build products that real users depend on."

## 3. One-minute version (the default — use this unless told otherwise)

> "Good morning. I'm Gokulakrishnan K, a Computer Science engineering student at Rajalakshmi Engineering College, graduating in 2027.
>
> Most of my learning has come from building real systems. I built the student portal, hostel management, gym management and food-ordering systems for my college, and they're in production use there today. At **Exovance** I worked on backend systems for timetable optimisation and hostel operations for over 10,000 students, using Django, PostgreSQL and OR-Tools. Then at **Firstsource** I worked on enterprise products — AI knowledge tools, interview-session workflows and RFP management — with FastAPI, Django, Redis and Docker, in a team that used Git-based reviews.
>
> Outside internships, my team was a **national winner of the Smart India Hackathon 2024**, among 50,000+ teams, and I'm the President of **DEVS REC**, our college developer community.
>
> My strengths are backend design, databases and turning a messy real-world requirement into working software. I'm now looking to join a product company where I can work on systems at scale and keep growing as an engineer."

## 4. Two-minute version (technical HR, final rounds, "tell me more")
Use the 1-minute version and add **one short story** after the internships:

> "One example I'm proud of is the timetable scheduler. Before it, timetables were `[fill in: how it was done before — by hand? how long did it take? what went wrong?]`. We modelled it as a constraint problem — classrooms, faculty assignments, staff preferences, no clashes — and solved it with OR-Tools, with live validation so admins could see conflicts immediately. `[fill in: the result — time saved, number of departments or sections.]` That taught me that the hard part of software is usually understanding the rules of the real world, not the code."

Only say the "before" and "result" parts with real facts; if you don't know exact numbers, describe it without numbers.

And add **one line about how you work**:

> "I like owning a feature end to end — talking to the people who'll use it, designing the database, building the API and putting it in production — and I'm comfortable with Java, Python, SQL, React and cloud deployment on Azure and Docker."

## 5. Version for Zoho (product company, Java-heavy)
Change the ending to show you know **why Zoho**:

> "...I'm applying to Zoho because it builds its own products end to end, from the database to the UI, and serves millions of businesses. That's the kind of engineering I've enjoyed most: owning a product and caring about the people who use it. I've been strengthening my Java, data structures and low-level design for this, and I'd love to grow as a product engineer here."

**Why this works for Zoho:** Zoho values people who **build things** and can learn deeply, more than people with certificates. Your live college systems are exactly that kind of proof.

## 6. Version for an AI/startup role
> "...Recently I've been building AI products — an interview-practice app with real-time voice using FastAPI WebSockets, Gemini and Deepgram, and an AI-powered LMS. I'm looking for a team that ships AI features into real products, not just demos."

## 7. Delivery tips
| Do | Don't |
|---|---|
| Speak at a calm pace; pause after each part | Rush because you're nervous |
| Look at the interviewer (or the camera online) | Read from the screen |
| Smile at the start and the end | Start with "So basically..." or "Myself Gokul" |
| Stop at ~60 seconds and let them ask | Talk for 4 minutes about every project |
| Say "my team" when it was a team | Claim the whole team's work |
| Practise aloud 10 times; record once and watch it | Memorise exact sentences |

**Small English fixes that matter:**
- "I'm Gokulakrishnan" / "My name is Gokulakrishnan" — not "Myself Gokulakrishnan".
- "I'm in my final year" — not "I'm doing final year".
- "I have experience in" / "I've worked with" — not "I'm having experience".
- "I completed an internship at" — not "I did my internship in".

## 8. Follow-up questions your intro will trigger
Your intro is designed to lead here — prepare all of them (answers in [03](03_project_and_internship_questions.md)):
1. "Tell me about the college systems. How many users? What was the hardest part?"
2. "What did you do at Firstsource? At Exovance?"
3. "What was your Smart India Hackathon problem statement, and what did you build?" → `[fill in: SIH problem statement and your part]`
4. "What does DEVS REC do? What did you do as President?"
5. "What's OR-Tools? How does the timetable solver work?"
6. "You use mostly Python. Why should we trust your Java?" (see [04](04_zoho_rounds_and_tricky_questions.md))
