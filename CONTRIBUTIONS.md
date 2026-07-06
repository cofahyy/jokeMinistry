#### ICEX_MJ01: Founding the Ministry
* **Date:** 2026-03-03
* **Team Members Present:** `elyperry`, `emisimps`, `cfahy`, `sergonza`
* **Roles:**
    * Repo Admin: `emisimps`
    * Process Lead: `elyperry`
    * Dev Lead: `cfahy`
    * QA Sentinel: `sergonza`
* **Summary of Work:** Established the MoJ Flask skeleton with GET /jokes and POST /jokes
  routes, wrote the first pytest test using GIVEN/WHEN/THEN format, and set up the
  Engineering Log repos for all team members.

* **Planted Problem:**
    * **What was the problem?** There was a non-fast-forward error when trying to push the icex/mj01-founding. It said the updates were rejected because the tip of the current branch was behind its remote counterpart.
    * **How did the team identify it?** We identified it by seeing it when we attempted to push icex/mj01-founding.
    * **How was it resolved?** It was fixed by pulling icex/mj01-founding.

* **Forward hook:** Next session (ICEX_MJ02), your team's runners will have different
  operating systems. Before class, make sure every team member's self-hosted runner
  is installed and shows as **Idle** in the repo's runner list.
---
# ICEX_MJ02: The Silliness Detector
* **Date:** 2026-03-05
* **Team Members Present:** `elyperry`, `sergonza`, `cfahy`, `emisimps`
* **Roles:**
    * Repo Admin: `elyperry`
    * Process Lead: `sergonza`
    * Dev Lead: `cfahy`
    * QA Sentinel: `emisimps`
* **OS Inventory:**
    * `elyperry` — [Windows 11 + 25H2]
    * `sergonza` — [MacOS + Sequoia 15.7.3]
    * `cfahy` — [Windows + 25H2]
    * `emisimps` — [Windows 11 + 25H2]
* **Runner that picked up the first push:** `@userX` (macOS) / `@userY` (Windows) / [etc.] Emisimps Windows 11 25H2
* **Summary of Work:** Configured self-hosted runners on all team members' laptops,
  wired up the GitHub Actions CI workflow, diagnosed and fixed the heterogeneous
  environment problem.

* **Planted Problem:**

    * **What was the problem?** [Symptom — what did the job log show?]
    *    The Problem was we were putting the a step at the wrong indentation level, thus getting a parse error. we had to update the indentation level. 
    * **What was the problem?** [Symptom — what did the job log show?] The runner enviornment was not setup correctly. The job log showed “pip is not recognized as the name of a cmdlet”, which is telling us that the enviornment does not have pip available.
    * **Which runners failed / which passed?** [Be specific — OS matters here] The windows runners failed because pip was not available on the PATH. After some fixes, all tests passed on both MacOS and windows
    * **Diagnostic process:** [What did you check? What told you where the problem was?] We checked the actions job log and noticed that there was an error occurring at the dependency installation step. There was a problem with the enviornment of the runner.
    * **Fix applied:** [What changed in ci.yml and why does it solve the problem?] We updated ci.yml and added actions/setup-python@v5 and python version 3.12. Another fix we added was changing python -m pip install to python -m pytest. These changes help keep the python environment consistent across all runners no matter the OS.

* **Forward hook:** Your CI pipeline now runs tests on every push. Next session
  (ICEX_MJ03), your data moves out of a Python list and into a real database.
  Think about what your CI pipeline will need to know about the database
  before the tests can run against it.
  
---
# ICEX_MJ03: The Official Ledgers
* **Date:** 2026-03-10
* **Team Members Present:** `sergonza`, `elyperry`, `cfahy`, `emisimps`, 'chdunc'
* **Roles:**
    * Repo Admin: `sergonza`
    * Process Lead: `emisimps`
    * Dev Lead: `elyperry`
    * QA Sentinel: `chdunc`
* **Summary of Work:** Defined User and Joke SQLAlchemy models, wired the App Factory
  pattern with Flask-Migrate, initialized the database, and documented schema decisions
  including deliberate data capture choices for v1.

## Planted Problem
* **What was the problem?**
  [Describe the symptom — e.g., "clean import, runtime error on first DB call"] The app failed to initialize because of a circular import that was occurring between app/models.py and app/__init__.py. The model.py imports db from app, __init__.py imports db from app.models, which resulted in Python attempting to load a partially initialized module.
* **How did the team identify it?**
  [Describe the diagnosis steps — commands run, output observed, hypothesis tested] QA sentinel ran the pytests and showed an import error saying that db couldn't be imported from a partially initialized module. We looked at the models.py and __init__.py and came to the conclusion that both files were importing one another, getting to the root of the error from running pytest tests/test_db_init.py.
* **How was it resolved?**
  [The fix, the commit reference, or — if unresolved — the next step] We resolved the issue by making sure the database object was in one place and imports in one single direction. db = SQLAlchemy() stayed in the models.py and app/__init__.py imports db from app.models. We ran pytest again, flask db migrate, and flask db upgrade, and the database was able to initialize without any errors.

## Forward Hook
Your schema is the foundation every future ICEX builds on. Next week (ICEX_MJ04),
you will write tests that verify this schema behaves correctly under valid input,
boundary conditions, and invalid input — at all three levels of the test taxonomy.
The decisions you documented today in `docs/schema.md` are the behaviors you will
be testing tomorrow.
--
# ICEX_MJ04: Upgrading the Detector
* **Date:** 2026-03-10
* **Team Members Present:** `sergonza`, `elyperry`, `cfahy`, `emisimps`, 'chdunc'
* **Roles:**
    * Repo Admin: `cfahy`
    * Process Lead: `elyperry`
    * Dev Lead: `sergonza` , 'chdunc'
    * QA Sentinel: `emisimps`
* **Summary of Work:**
* Added a parallel flake8 linting CI job; wrote a
  three-level test suite for POST /jokes using GIVEN/WHEN/THEN format;
  ran pytest --cov and observed coverage output.

## Planted Problem
* **What was the problem?**
  [Describe the symptom — e.g., "clean import, runtime error on first DB call"]
  The problem was we had some issues with the last few in class assignments. they added up
* **How did the team identify it?**
  [Describe the diagnosis steps — commands run, output observed, hypothesis tested]
  we went to work on the assignments and it didnt work. 
* **How was it resolved?**
  [The fix, the commit reference, or — if unresolved — the next step] we went though step by step and figured out what we needed to solve. 
   
   ## Coverage Output
================================= tests coverage ==================================
_________________ coverage: platform win32, python 3.14.2-final-0 _________________

Name                    Stmts   Miss  Cover
-------------------------------------------
app\__init__.py            11      0   100%
app\extensions.py           2      0   100%
app\models.py              18      2    89%
app\routes\jokes.py        20      0   100%
conftest.py                 0      0   100%
tests\conftest.py          13      6    54%
tests\test_db_init.py      15      0   100%
tests\test_jokes.py        45      0   100%
-------------------------------------------
TOTAL                     124      8    94%
================================ 7 passed in 0.28s ================================
C:\Users\Emily\sp26-team-08-moj\.venv\Lib\site-packages\_pytest\unraisableexception.py:33: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x000002A3410324D0>
  gc.collect()
ResourceWarning: Enable tracemalloc to get the object allocation traceback
   

## Individual Extension Route Assignments
| Team Member | Claimed Route / Function |
|---|---|

| `@chdunc` | test_submit_joke_valid(client):|
| `@emisimps` | test_submit_joke_max_length(client)|
| `@sergonza` | test_submit_joke_empty_text(client)|
| `@cfahy` |test_submit_joke_over_max_length(client)
| @elyse | test_submit_joke_whitespace_only(client)|



| `@chdunc` |Submit_joke_valid | Submit a valid joke
| `@emisimps` | Submit_joke_max_length| Submit a joke with character length 500
| `@sergonza` |Submit_joke_empty_text | Submit a joke with no text
| `@cfahy` |Submit_joke_over_max_length | Submit a joke with character length >500

## Forward Hook
Your test suite now specifies what POST /jokes should do — at every level.
Next week (Cycle 1 Close), your team will assess the health of the full
test suite across all routes. The gap between what you tested today and
what the full app does is the gap you will document in the Test Health block.
Start thinking now: which routes have no tests at all?

# ICEX_MJ05: Joke Teller Licenses
* **Date:** 2026-03-24
* **Team Members Present:** `sergonza`, `elyperry`, `cfahy`, `emisimps`, 'chdunc'
* **Roles:**
    * Repo Admin: `chdunc`
    * Process Lead: `sergonza`
    * Dev Lead: `elyperry` , 'cfahy'
    * QA Sentinel: `emisimps`
**assinged routes**


| `@chdunc` |Submit_joke_valid | Submit a valid joke
| `@emisimps` | Submit_joke_max_length| Submit a joke with character length 500
| `@sergonza` |Submit_joke_empty_text | Submit a joke with no text
| `@cfahy` |Submit_joke_over_max_length | Submit a joke with character length >500


* **Summary of Work:**
* Installed UserMixin, and added auth systems to the MOJ. Created login framwework

## Planted Problem
* **What was the problem?**
  [Describe the symptom — e.g., "clean import, runtime error on first DB call"]
  The problem was we had some issues with the last few in class assignments. they added up
* **How did the team identify it?**
  [Describe the diagnosis steps — commands run, output observed, hypothesis tested]
  we went to work on the assignments and it didnt work. 
* **How was it resolved?**
  [The fix, the commit reference, or — if unresolved — the next step] we went though step by step and figured out what we needed to solve. 


* **Forward Hook:** Next time, we meet the attacker. ICEX 6 applies STRIDE to the
  endpoints you just built — every route you wrote today becomes an attack surface
  to enumerate and harden.


ICEX_MJ06: Forging Unforgeable Licenses Date: 2026-03-10 Team Members Present: sergonza, elyperry, cfahy, emisimps Roles: Repo Admin: elyperry Process Lead: emisimps Dev Lead: cfahy QA Sentinel: sergonza Summary of Work: Planted Problem What was the problem? [Describe the symptom — e.g., "clean import, runtime error on first DB call"] How did the team identify it? How was it resolved? Forward Hook

#### ICEX_MJ06: icex/mj06-security
* **Date:** 2026-03-03
* **Team Members Present:** `elyperry`, `emisimps`, `cfahy`, `sergonza`, 'chdunc'
* **Roles:**
    * Repo Admin: `emisimps`
    * Process Lead: `elyperry` , "sergonza"
    * Dev Lead: `cfahy`
    * QA Sentinel: `emisimps`
* **Summary of Work:** Established the MoJ Flask skeleton with GET /jokes and POST /jokes
  routes, wrote the first pytest test using GIVEN/WHEN/THEN format, and set up the
  Engineering Log repos for all team members.

* **Planted Problem:**
    * **What was the problem?**
    *    the planted problem was an sentax error in the yaml code- it constianed || which is incorrect 
    * **How did the team identify it?** We identified it by oberving the error code on the runners 
    * **How was it resolved?** It was fixed by replacing the || with correct code structure
    * Source: https://www.cloudbees.com/blog/yaml-tutorial-everything-you-need-get-started

* **Forward hook:** Next time, MoJ gets an opinion system. ICEX 7 adds three-axis
  attributed ratings — funniness, appropriateness, and originality. Every threat in
  your STRIDE table applies to the rating endpoints too. The security issues you
  opened today are the backlog you carry into feature development.


# ICEX 7: The Department of Conditions and Alarm
* **Date:** 2026-03-31
* **Team Members Present:** sergonza, elyperry, cfahy, emisimps, chdunc 
* **Roles:**
    * Repo Admin: cfahy
    * Process Lead: sergonza
    * Dev Lead: elyperry, chdunc
    * QA Sentinel: emisimps
* **Summary of Work:** Implemented MoJ's three axis rating feature. We added the rating model, the rating endpoints, and created tests for different paths. We also identified and fixed the planted problem.

### Planted Problem (either one)
* **What was the bug?** onupdate=datetime.utcnow was present but default=datetime.utcnow was missing.
* **What was the consequence?** Every newly inserted row has `updated_at = NULL`
* **How was it resolved?** Added `default=datetime.utcnow` alongside `onupdate=datetime.utcnow`, and this ensures that each inserted row has has a default date time instead of null

### Security Carry-Forward
* **STRIDE threat 1 from ICEX 6 that applies to ratings:** [Threat name + 1-2 sentence explanation of how it applies to the rating endpoints]
Tampering - The rating endpoints take the user input, a user could try to submit invalid scores, change values from the set range, or change requests before they reach the server. The API should validate the three rating fields before saving to the database.
* **STRIDE threat 2 from ICEX 6 that applies to ratings:** [Threat name + 1-2 sentence explanation]
Information Disclosure - If rating endpoints return raw erros, they could expose SQL errors, stack traces or file paths. To combat this, the API should return simple error messages and avoid leaking technical details in the responses.
* **Evidence & Reflection:** The POST endpoint is non-idempotent and the PUT endpoint is idempotent. In one sentence: what would break in MoJ's user experience if both were non-idempotent (both POST)?

# ICEX 8: The Minutes of the Ministry
* **Date:** 2026-04-22
* **Team Members Present:** `cfahy`, `elyperry`, `emisimps`, `sergonza`, `chdunc`
* **Roles:**
    * Repo Admin: `elyperry`
    * Process Lead: `emisimps`
    * Dev Lead: `cfahy`, `sergonza`
    * QA Sentinel: `chdunc`
* **Summary of Work:** Implemented structured JSON logging into MoJ. Configured the formatter and handler, added log calls following the correct structures and existing routes.

### Planted Problem
* **What was the bug?** `EXTRA_FIELDS = ("event", "user_id")` — hardcoded two-item allowlist
* **What was the consequence?** Any extra field beyond `event` and `user_id` passed via `extra={...}` is silently dropped from JSON log output. No exception is raised, making the data loss invisible. In a production audit trail this could mean
missing IP addresses, session IDs, or other forensic fields.
* **How was it resolved?** Replaced the static tuple with a dynamic sweep of `record.__dict__` against a `frozenset` of standard `LogRecord` attributes, so all injected extra fields are captured regardless of name or count.


### Spec → Implementation Map
| Team Best Event | Category | Implemented? | Notes |
|-----------------|----------|-------------|-------|
| Failed login attempt | Auth | ✅ | `login_failure` in POST /login; logs `event`, `attempted_username`, `endpoint`, `status_code` |
| Successful login | Auth | ✅ |  `login_success` in POST /login; logs `event`, `user_id`, `endpoint`, `status_code` |
|Access denied to protected resource | Error | ✅ | `admin_access_denied` in admin route; logs `event`, `user_id`, `endpoint`, `status_code` |
| User registration | Auth | ✅ | `register_success` in POST /register; logs `event`, `user_id`, `endpoint`, `status_code` |
| Joke Submission | Content | ✅ | `joke_created` in POST /jokes; logs `event`, `joke_id`, `endpoint`, `status_code` |
| Rating submission | Interaction | ✅ | `rating_created` in POST /jokes/<id>/ratings; logs `event`, `user_id`, `joke_id`, rating fields |
| Logout termination | Error | ✅ | `logout` in POST /logout; logs `event`, `user_id`, `endpoint`, `status_code` |
| Repeated failed login threshold exceeded | Auth | ✅ | `login_failure` in POST /login; logs `event`, `attempted_username`, `endpoint`, `status_code`|
| Data Deletion | Interaction | ⏳ | No data deletion system has been implemented yet. |
| Access to sensitive data | Auth | ✅ | `admin_access_denied` in admin route; logs `event`, `user_id`, `endpoint`, `status_code` |
| [event from W10] | Auth / Content / Interaction / Error | ✅ / ⏳ Deferred / ➕ Discovered | [brief note] |

* **Evidence & Reflection:** JSONFormatter now emits structured JSON for every significant event. 
After Phase 2 auditing, the JSONFormatter now emits structured JSON for all critical events. In production, if a user claimed “I never submitted that joke,” the log fields timestamp, user_id, joke_id, submission_status, and endpoint would provide verifiable proof of whether the action occurred.
This work demonstrates that logging now supports multiple dimensions—client accountability, operational monitoring, support troubleshooting, and regulatory compliance while minimizing sensitive data exposure. Shared events like login attempts, joke submissions, and permission denied actions provide a complete audit trail and address potential STRIDE threats.

# ICEX 9: The Great Joke-O-Meter
* **Date:** 2026-04-22
* **Team Members Present:** `@sergonza`, `@elyperry`, `@chdunc`, `@emisimps`, `@cfahy`
* **Roles:**
    * Repo Admin: `@sergonza`
    * Process Lead: `@elyperry`
    * Dev Leads: `@chdunc`, `@emisimps`
    * QA Sentinel: `@cfahy`
* **Summary of Work:** Our team added a new versioned API endpoint at `GET /api/v1/jokes/count`. We also wrote tests for the endpoint, added the API contract in `docs/api.md`, and made sure the endpoint followed the same response format as the rest of the project. In addition, we added structured logging and JSON error handling so the new endpoint behaves more consistently and is easier to test and maintain.

### API Contract Reflection
* **Contract completeness:** Yes, I think a developer could build a basic `fetch()` request using only `docs/api.md` because the document includes the endpoint path, HTTP method, expected success response, and error responses. One thing that could still be improved later is adding more detail about how this endpoint would connect to pagination or future frontend features.
* **Pagination question:** If `GET /jokes` returned all jokes and there were 10,000 jokes, that would be inefficient because the client would have to load too much data at once. The joke count endpoint helps by letting the frontend first learn how many total jokes exist, which makes it easier to design pagination and request smaller sets of data instead of everything at once.

# ICEX 10
# ICEX 10: The Display Terminal
* **Date:** 2026-04-23
* **Team Members Present:** `@sergonza`, `@elyperry`, `@chdunc`, `@emisimps`, `@cfahy`
* **Roles:**
    * Repo Admin: `@elyperry`
    * Process Lead: `@sergonza`
    * Dev Lead: `@cfahy`, `@chdunc`
    * QA Sentinel: `@emisimps`
* **Summary of Work:** [We updated the repo, adding in the frontend folder. We are finally starting to catch up!]

### Timing Report
* **Start time:** [11:20 pm]
* **End time:** [12:05 am]
* **Total elapsed:** [45 minutes]
* **Biggest time sink:** [What took the longest was getting the computers to install the dependencies and extensions]
* **Comfort level with React after this ICEX:** [3, would like some more practice before being left with it]

### Component Tree
Paste or describe the component tree for your app (see Process Lead's sketch):
* **App** — owns: [what data/state]
  * **JokeCount** — receives: [Jokes.length count for number of jokes]
  * **JokeList** — receives: [Jokes array for all the jokes]

### Reflection
* **Props vs. state:** In your own words, what is the difference between a prop and a state variable? Which component in this ICEX owns state? Which components only receive props?
Props are read-only values passed between componenets while state can change and 'edit' the component

* **The seam:** The `JOKES` array at the top of `App.jsx` is hardcoded. Next week, `fetch()` will replace it with data from the Flask API. Which files would need to change? Which files would stay exactly the same? What does that tell you about how this code is organized?
We will need to change App.jsx because it will change to fetch. JokeList.jsx and JokeCount.jsx should be the same because their functionality will stay the same. This shows that the code is organized in a way that separates each level of functions.

# ICEX 11: The Ministry's Two-Speed Dispatch
* **Date:** 2026-04-14
* **Team Members Present:** `@cfahy`, `@sergonza`, `@elyperry`, `@emisimps`, `@chdunc`
* **Roles:**
    * Repo Admin: `@chdunc`
    * Process Lead: `@cfahy`
    * Dev Lead: `@elyperry`, `@emisimps`
    * QA Sentinel: `@sergonza`
* **Summary of Work:** Replace ICEX 10’s hardcoded joke data with live API calls by building GET /api/v1/jokes, configuring CORS, and wiring React components to fetch data on mount with three-state rendering. Fail-Safe Defaults, Separation of Concerns, and Principle of Least Privilege.

### Separation of Concerns — The Proof
* **Which files changed** pp/init.py, app/routes/api_v1/jokes.py, frontend/src/App.jsx, docs/api.md, tests/test_api_v1_jokes.py, .gitignore, CONTRIBUTIONS.md
* **Which files did NOT change?** ontend/src/components/JokeList.jsx, frontend/src/components/JokeCount.jsx
* **What does this tell you** The child components did not require any changes  because they only depend on props, not on how data is fetched. Allows the backend data source to be replaced without modifying any UI components.

### Timing Report
* **Start time:** 3:00 pm
* **End time:** 7:12 pm
* **Total elapsed:** 240 minutes
* **Biggest time sink:** The biggest time sink was debugging the files in
order to get the proper output on the browers, as the database was not set up.
* **Comfort level with React after this ICEX:** 4


### CORS Reflection
* **What is CORS protecting against?** CORS prevents unauthorized websites from making requests to our backend through a user’s browser and accessing sensitive data without permission, especially when users are authenticated.
* **Why a whitelist, not a wildcard?** Using a whitelist ensures that only trusted origins like our React frontend can access the API. If we used origins="*", any website could send requests to our backend, which would be unsafe for endpoints involving user data or authentication.

### Contract Verification
* **Did `docs/api.md` match the actual response?** /api/v1/jokes matched the documented structure. It only returned id, test, and author. No mismatches were found, so no fixes were required.