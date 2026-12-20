# DevOps Labs

Web development exercises and a local HTTP service by Sayana. [View my portfolio →](https://github.com/smeyrambekkyzy-crypto)

## Users API

[Explore the service](users-api) · **Node.js / HTTP / JSON**

Create, read, update and delete in-memory users. Run these commands with Node.js 22+ from the repository root. The service uses only built-in modules.

```sh
node --test users-api/server.test.js
node users-api/server.js
```

Open http://127.0.0.1:3000/users to inspect the list. Use sample data only.

## Exercises

| Lab | What to try |
| --- | --- |
| [Hello World](labs/hello-world) | Open index.html and change the background in the linked stylesheet. |
| [Product cards](labs/product-cards) | Resize the page and try the detail buttons. |
| [JavaScript arithmetic](labs/javascript) | Run `node labs/javascript/arithmetic.js` and compare the zero guard with `division.js`. |

## Deployment example

[StudyHub](https://github.com/smeyrambekkyzy-crypto/devops-1) uses GitHub Actions to lint a React site, build it with Vite and publish the result to [GitHub Pages](https://smeyrambekkyzy-crypto.github.io/devops-1/).
