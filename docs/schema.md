# MoJ Schema Decisions — ICEX_MJ03

## Models

### User
| Field         | Type                 | Nullable | Notes                           |
| ------------- | -------------------- | -------- | ------------------------------- |
| id            | Integer              | No       | Primary key for each user       |
| username      | String(80)           | No       | Must be unique to identify user |
| password_hash | String(256)          | No       | Stores hashed password          |
| jokes         | Relationship to Joke | N/A      | One user can submit many jokes  |

### Joke
| Field        | Type        | Nullable | Notes                                                            |
| ------------ | ----------- | -------- | ---------------------------------------------------------------- |
| id           | Integer     | No       | Primary key for each joke                                        |
| text         | String(500) | No       | Stores joke content                                              |
| submitted_by | Integer     | No       | Records which user submitted the joke (foreign key to `user.id`) |
| created_at   | DateTime    | No       | Stores when the joke was created                                 |


## Data Capture Decisions

### Fields captured in v1 that are not displayed in v1
For each field below, explain: (1) what it enables, (2) why it cannot be reconstructed later.

- `submitted_by`:
It records which user has entered each joke, and the information can't be reconstructed later if it's not stored at inerstion time. If a joke is saved wihtout the user link, there is no real way to determine who it was submitted by. Features like leaderboards, joke history are possible without the need to guess ownership data. This field is captured in v1, knowing that no attribution is displayed in v1. 
- `created_at`:
Captured in v1. Preserves when jokes are entered in the system, and the timestamps can't be reconstructed reliably afterwards if it's not stored when the row was created. There are unreliable substitutes like migration dates, timestamps from files, and order of inersertion for the creation of time of a specific record. Getting it now would enable future features like sorting newest jokes, filtering (dates), audit history.. This is considered an MVP exception because the system most likely will not show the value, but it would lose information by failing to collect it now.
## Deferred Fields
Fields explicitly excluded from v1 with a known migration path:

- `quality_score`: deferred to Cycle 3 (Ollama integration). Will be added via `flask db migrate`.