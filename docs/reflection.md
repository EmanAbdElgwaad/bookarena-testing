Individual Reflection

Name: Eman Elsayed Mohamed AbdElgwaad (320230193)
Course: CSC411 - Software Verification and Validation
System under test: BookArena Library Management System

1. What I did
I tested an open-source library system (Flask, SQLAlchemy, SQLite) from start to end. I set up Git and GitHub, wrote a test plan with 10 risks, and reviewed the requirements for gaps and ambiguities. I ran flake8 and bandit, designed tests with equivalence partitioning, boundary value analysis, a decision table and state transitions, and wrote automated tests at four levels (component, integration, system, acceptance). I added one new feature, a maximum of 5 active loans per member, using three TDD cycles, ATDD and BDD. I measured coverage before and after, ran a Locust performance experiment at three load levels, and set up a CI pipeline on GitHub Actions with one green run and one controlled red run. I recorded six defects with evidence and wrote a completion report with a conditional go recommendation.

2. What I found
My first defect was found by using the system by hand: the Transactions page crashed when a book was borrowed and not yet returned. I wrote a failing test first, then fixed the template in a separate commit, so the Git history shows the failure and the fix. I also found a constructor that ignores its return_date argument, a crash when adding a duplicate ISBN-13, and a gap in the requirements: a book can be lent to two members at once.

3. What I learned
- In TDD the test must fail first (Red), then I write the smallest code that passes (Green), then I clean up (Refactor). Each step was its own commit.
- 100% coverage does not mean the code is correct. calculate_total_fine is 100% covered, but it ignores the fine on books that were returned late. That is a gap in the requirement, which a coverage number cannot show.
- Reading the requirements carefully (static testing) finds problems before any test runs.
- Evidence matters: every result in my reports comes from a real run, with logs, screenshots and commits.

4. Difficulties and how I solved them
- Running tests without damaging real data: I made the database URL configurable and used a separate test database, with a safety check in the test setup.
- Dates: the loan state is computed from dates, so I created loans with fixed due dates in the tests instead of waiting for time to pass.
- The CI did not run on my demo branch because the workflow was limited to main. I changed the workflow so it runs on every push, and the controlled failure then appeared.
- Two known defects made the pipeline red, so I marked them as strict expected failures (xfail) and documented them in the defect register.

5. Limits and what I would improve
The performance numbers come from one machine with the server and Locust together, so they are approximate. My explanation for the slowness at 30 users (SQLite write locking) is a hypothesis, not proven. Next time I would start the CI earlier and fix the open defects with confirmation tests.

6. My contribution
I carried out the technical work in this repository myself: test planning, test design, test automation, TDD/ATDD/BDD, performance testing, CI, defect management and the reports. All commits are under my name.
My teammate Reem Ahmed Amin took part in choosing the system and reviewing the proposal.
7. Links to my work
- Repository: https://github.com/EmanAbdElgwaad/bookarena-testing
- Defect register: docs/defect_register.md
- Traceability matrix: docs/traceability_matrix.md
- TDD history: see git log (Red, Green and Refactor commits)
- CI runs: https://github.com/EmanAbdElgwaad/bookarena-testing/actions
