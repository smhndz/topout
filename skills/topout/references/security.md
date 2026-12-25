# Security

## Rules while building

**Who may do what**
- Every request is refused unless a rule allows it. Check on the server, on every route, including the ones the screen hides.
- Load a record together with its owner: "order 7 of this customer", not "order 7". Someone else's record answers 404.
- Role, price, discount, owner and status never come from the browser. The browser sends which items and how many. The server looks up the rest.

**Logging in**
- Hash passwords with Argon2id, scrypt or bcrypt, using a maintained library. Allow long passwords.
- Sessions in cookies with HttpOnly, SameSite=Lax and Secure outside localhost. A new session id after login, and a logout that ends it on the server.
- Limit tries per account and per address. Use the same answer for "no such account" and "wrong password".
- Also limit sign-up, password reset, and anything that sends messages or costs money.

**Input and output**
- Validate every body, parameter and header against a schema, with a maximum size. Refuse unknown fields.
- Parameterised queries only. Escape output with the framework, and do not insert raw HTML.
- Uploads: check the real type, limit the size, choose the file name yourself, store outside the web folder.
- If the server opens an address the user typed, allow only known hosts.

**Money and rules**
- Refuse zero, negative, huge and fractional quantities.
- A repeated request, such as a double tap on "Pay", must not do it twice. Use a unique key per attempt.
- Two people taking the last item: one wins. Test it with requests at the same time.
- A status only moves along allowed steps. A paid order does not go back to open.
- Card numbers never touch this system. Use a payment provider and verify the signature of its messages.

**Around it**
- Headers: Content-Security-Policy, X-Content-Type-Options, frame-ancestors or X-Frame-Options, Referrer-Policy, and HSTS behind HTTPS.
- Errors show the user a short message. Details go to the log.
- No secret in the code, the browser bundle or the git history. Generate them at setup.
- Run the package manager's audit. Record who changed prices, roles and refunds.

## docs/attack.json

Describe the actors and the attacks for this system. Use the seeded test accounts. The tool only talks to this computer or a private network.

```json
{
  "base": "http://localhost:3000",
  "login": { "path": "/api/login", "fields": { "email": "$user", "password": "$password" } },
  "actors": {
    "anna": { "user": "anna@example.com", "password": "..." },
    "ben":  { "user": "ben@example.com",  "password": "..." }
  },
  "checks": [
    { "name": "Anna reads her own order", "as": "anna", "path": "/api/orders/1", "expect": [200] },
    { "name": "Ben reads his own order", "as": "ben", "path": "/api/orders/2", "expect": [200] },
    { "name": "Ben reads Anna's order", "as": "ben", "path": "/api/orders/1", "expect": [403, 404] },
    { "name": "Nobody reads Anna's order", "path": "/api/orders/1", "expect": [401, 403, 404] },
    { "name": "Minus three burgers", "as": "ben", "method": "POST", "path": "/api/orders",
      "json": { "items": [{ "id": 1, "quantity": -3 }] }, "expect": [400, 422] }
  ],
  "load": [
    { "path": "/", "weight": 3 },
    { "path": "/api/menu", "weight": 5 },
    { "path": "/api/orders/1", "as": "anna", "weight": 2 }
  ]
}
```

- `login.fields` is sent as JSON. Add `"form": true` to send a form. If login returns a token instead of a cookie, add `"token": "data.token"` with its place in the answer.
- `expect_missing` lists text that must not be in the answer, and `expect_text` text that must be. Use them when a wrong price would still answer 200.
- `parallel: 10` sends the same request ten times at once, and `max_ok: 1` says how many may succeed.

Write a check for each of these that exists in the system: every role against every other role's pages and actions, every record type read and changed by a stranger, a changed price, role or owner in the body, bad quantities, a skipped or repeated step, a double submit, and the last item taken twice. Give every actor at least one check that must succeed. Otherwise a login that fails looks like perfect security.

The tool adds its own checks: headers, cookie flags, files that must not be public, foreign origins, broken JSON, and the limit on wrong passwords.

## For the reviewer

You did not build this. Read the routes and the code behind them, and look for:
1. A route without a permission check, or a record loaded by id alone.
2. A value from the browser that is trusted: price, role, owner, status, address.
3. Two steps that go wrong if two people do them at once.
4. A business rule that can be skipped by calling the steps in another order.
5. Errors that are swallowed, so that a failure looks like success.
6. Secrets, test accounts or debug routes that would reach production.
7. A claim in the documents that the code does not support.

Report at most ten findings, worst first, each with file and line and the request that shows it. Leave out style.
