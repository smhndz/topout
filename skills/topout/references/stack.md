# From answers to architecture

## Numbers first

- **Requests per second** at the peak = people at the same moment / 5. A person acts about every ten seconds, and one action makes about two requests. Screens that update live, such as a kitchen display, count as open connections instead.
- **Data per year** = records per day x 365 x about 1 KB, plus files.
- **Allowed loss** = how much work the user can afford to redo. It sets how often to back up.

Write the three numbers in `docs/BUILD.md`.

## Size

| Size | Signs | Shape |
|---|---|---|
| Small | up to about 200 people at once, one business | one application, one database, one server |
| Medium | up to about 5,000, or several branches, or an hour of downtime hurts | the same application in two copies behind a proxy, managed database, shared store for sessions and limits |
| Large | above that, or teams that release separately | start as medium, with modules that can be split. Write down the first part to split and the number that triggers it |

In every size the code is one application divided by business area, such as menu, orders and payments. Each area owns its tables and the others call its functions. That is what makes growth possible later. Do not start with microservices.

## Language

First see what is installed and what the person who looks after it knows. A familiar tool beats a slightly better one.

| The system is mostly | Choose | Why |
|---|---|---|
| Forms, lists, dashboards, a public site | TypeScript, full-stack framework | one language for screen and server |
| Many open connections or heavy traffic, little screen work | Go | low memory per connection |
| Data analysis, documents, machine learning | Python | the libraries live there |
| Inside a company that already runs .NET or Java | that one | someone can maintain it |
| A phone app | React Native with Expo, and one of the servers above | one codebase for both phones |

## Database

- **PostgreSQL** by default.
- **SQLite** if it is small, runs on one server and few people write at the same second. It needs no separate service. Turn on WAL and foreign keys.
- Something else only if the data truly has another shape, next to one of the two above.

Money is an integer in the smallest unit, or a decimal type. Never a float. Times are stored in UTC. Rules that must never break, such as "one booking per table and time", are constraints in the database, not only checks in the code. Anything that changes stock, seats or balances runs in a transaction. Every column used to filter or join gets an index.

## Add these only when the condition is true

| Part | Condition |
|---|---|
| Cache in the application | the same read is slow or very frequent, and slightly old data is fine. Say how it is cleared |
| Redis | more than one copy of the application needs to share sessions, limits or a cache |
| Background jobs | something takes over a second or calls another company, such as email. Start with a table in the database |
| CDN | many images, or visitors far from the server |
| Search engine | database search was tried and was too slow |

## Always

Migrations in files. Settings from the environment, checked at start, with an `.env.example`. Structured logs without passwords or tokens. A `/health` address that checks the database. A clean stop that finishes open requests. Timeouts on every outside call. Pages for every list.

If a tool you want is not installed, choose one that works without it or tell the user the exact install command. Do not install system software by yourself.
