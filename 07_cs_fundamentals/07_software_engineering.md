# 07 – Software Engineering and Tools

## 1. SDLC (Software Development Life Cycle)

```mermaid
flowchart LR
    R[Requirements] --> D[Design] --> I[Implementation] --> T[Testing] --> Dep[Deployment] --> M[Maintenance]
    M -.feedback.-> R
```

| Model | Idea | Good when | Weakness |
|---|---|---|---|
| **Waterfall** | Each phase once, in order | Requirements fixed and clear (government, defence) | Late feedback; changes are expensive |
| **V-model** | Waterfall with a test phase matched to each design phase | Safety-critical software | Rigid |
| **Iterative / Incremental** | Build in pieces, improve each round | Big systems | Needs good planning |
| **Spiral** | Iterations driven by risk analysis | Large, risky projects | Costly, complex |
| **Agile** | Short cycles, working software often, welcome change | Most product companies today | Needs an involved customer, less up-front documentation |

## 2. Agile and Scrum
**Agile manifesto values:** individuals and interactions, working software, customer collaboration, responding to change (over processes and tools, comprehensive documentation, contract negotiation, following a plan).

**Scrum:**
- **Roles:** Product Owner (what to build, owns the backlog), Scrum Master (removes blockers, guards the process), Development team.
- **Events:** Sprint (1–4 weeks), Sprint planning, **Daily stand-up** (what I did, what I'll do, blockers), Sprint review (demo), Retrospective (how to improve).
- **Artifacts:** Product backlog, Sprint backlog, Increment.
- **User story:** "As a *student*, I want *to book a hostel room online* so that *I don't queue at the office*." With acceptance criteria and story points.

**Kanban:** a board (To do → In progress → Review → Done) with **WIP limits** and continuous flow instead of sprints.

## 3. Testing

| Type | What it checks | Who / tool |
|---|---|---|
| **Unit** | One method/class alone | Developer; JUnit, pytest |
| **Integration** | Parts working together (service + DB) | Developer; Testcontainers |
| **System / end-to-end** | Whole app like a user | QA; Selenium, Playwright, Cypress |
| **Acceptance (UAT)** | Meets the customer's needs | Customer / business |
| **Regression** | Old features still work after a change | Automated test suite in CI |
| **Smoke** | The build basically works (app starts, login works) | First check after deploy |
| **Sanity** | A specific fix works | Quick, focused |
| **Performance / load / stress** | Speed under expected / peak / beyond-peak load | JMeter, k6, Gatling |
| **Security** | Vulnerabilities | OWASP ZAP, pen testing |

- **Black-box vs white-box:** test from outside without seeing code vs with knowledge of the code (coverage of branches).
- **Verification vs validation:** "are we building the product right?" (reviews, specs) vs "are we building the right product?" (does it meet needs).
- **TDD:** write a failing test → write code to pass → refactor ("red, green, refactor").
- **Test pyramid:** many unit tests, fewer integration tests, a few end-to-end tests.
- **Mocking:** replace a real dependency (payment API) with a fake in tests (Mockito).
- **Bug life cycle:** New → Assigned → Open → Fixed → Retest → Verified → Closed (or Reopened / Rejected / Deferred). **Severity** = impact on the system; **priority** = how soon to fix.

## 4. Git

```mermaid
flowchart LR
    W[Working directory] -->|git add| S[Staging area]
    S -->|git commit| L[Local repository]
    L -->|git push| R[Remote: GitHub]
    R -->|git fetch / pull| L
```

| Command | Use |
|---|---|
| `git init` / `git clone url` | Start / copy a repo |
| `git status`, `git diff`, `git log --oneline --graph` | See state and history |
| `git add file` / `git commit -m "msg"` | Stage / save a snapshot |
| `git branch feature-x` / `git switch feature-x` | Create / move to a branch |
| `git merge feature-x` | Join branches with a merge commit (keeps history) |
| `git rebase main` | Replay your commits on top of `main` (straight history; don't rebase shared branches) |
| `git fetch` vs `git pull` | Download only vs download + merge |
| `git stash` / `git stash pop` | Put unfinished work aside / bring it back |
| `git reset --soft/--mixed/--hard HEAD~1` | Undo commits: keep staged / keep files / throw away changes |
| `git revert <commit>` | New commit that undoes an old one (safe for shared history) |
| `git cherry-pick <commit>` | Copy one commit to the current branch |

**Merge conflict:** both branches changed the same lines; Git marks `<<<<<<< ======= >>>>>>>`; you edit, `git add`, commit.

**Branching flow used in teams:** `main` always deployable → feature branch per task → pull request → code review + CI → merge.

## 5. CI/CD and deployment
- **CI (Continuous Integration):** every push runs build + tests automatically (GitHub Actions, Jenkins, Azure Pipelines).
- **CD (Continuous Delivery / Deployment):** every passing build is ready to release / released automatically.
- **Deployment strategies:** rolling (replace servers a few at a time), blue-green (switch traffic to a new copy, switch back if broken), canary (send 5% of users to the new version first).
- **Environments:** dev → staging (like production) → production.

## 6. Docker and containers
- **Image:** a read-only template (app + runtime + libraries), built from a `Dockerfile`. **Container:** a running instance of an image.
- **Container vs VM:** containers share the host OS kernel (start in seconds, small); VMs each run a full OS on a hypervisor (heavier, stronger isolation).
- `docker build -t app .`, `docker run -p 8000:8000 app`, `docker ps`, `docker logs`, `docker compose up` (app + DB + Redis together).
- **Kubernetes:** runs and manages many containers across machines: scaling, restarts, rolling updates, service discovery.

## 7. Design principles (beyond SOLID)
- **DRY:** don't repeat yourself. **KISS:** keep it simple. **YAGNI:** don't build what you don't need yet.
- **Separation of concerns:** UI, business logic and data access in separate layers (MVC).
- **Coupling and cohesion:** aim for **low coupling** (modules know little about each other) and **high cohesion** (each module does one focused job).
- **Code review checklist:** correctness, readability, tests, security (input validation, secrets), performance, naming.

## 8. Interview questions
1. **Which SDLC model did you use in your internship?** Agile/Scrum style: sprints, stand-ups, Git-based pull requests and reviews (speak about your real experience).
2. **Verification vs validation?** Built right vs right thing built.
3. **Unit vs integration test?** One unit in isolation vs components together.
4. **Smoke vs sanity testing?** Broad shallow check of a new build vs narrow check of one fix.
5. **Severity vs priority?** Impact vs urgency (a typo in the company name on the home page: low severity, high priority).
6. **Merge vs rebase?** Merge keeps the true history with a merge commit; rebase rewrites your commits onto the latest base for a linear history.
7. **`git reset` vs `git revert`?** Moves the branch back (rewrites history) vs adds an undo commit (safe on shared branches).
8. **What is CI/CD?** Automatically build and test every change, and deliver it to production through a pipeline.
9. **Container vs virtual machine?** Shares the host kernel, lightweight vs full OS per VM.
10. **What is technical debt?** Shortcuts that save time now but cost more later; pay it down with refactoring.
