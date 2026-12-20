# Users API

A local CRUD service built with the Node.js HTTP module. [server.js](server.js) handles routing, JSON validation and an in-memory list. [server.test.js](server.test.js) runs requests against a temporary loopback port.

## Quick start

From the repository root with Node.js 22+, run the tests and start the service. No packages or credentials are required.

```sh
node --test users-api/server.test.js
node users-api/server.js
```

In a second terminal, try the following.

```sh
base=http://127.0.0.1:3000/users
curl "$base"
curl -H 'Content-Type: application/json' -d '{"name":"Demo"}' "$base"
curl "$base/2"
```

| Route | Methods | Purpose |
| --- | --- | --- |
| /users | GET, POST | List users or add a name |
| /users/:id | GET, PUT, PATCH, DELETE | Read, replace, edit or remove a record |

POST, PUT and PATCH accept a JSON object with a nonempty string named `name`. Invalid input returns 400, unknown records 404, unsupported methods 405 and bodies over 16 KiB 413.

**Local demo only.** Anyone with access to the port can change the records. Use fictional data. The server binds to 127.0.0.1 and resets on restart. Keep it off the public internet.
