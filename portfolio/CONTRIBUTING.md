# Adding a project

1. Check ownership, visibility and redistribution rights. Keep private work local until publication is approved. Review staged files and history for credentials, personal information, screenshots, logs and private endpoints. Rotate any exposed credentials.
2. Choose a unique lowercase kebab-case slug. Check links, package metadata, Pages base paths and workflow triggers. Preserve existing history and license files.
3. Add a short description, relevant topics, stack, file map, setup, tests, limitations and screenshots. Ignore generated files and private settings. Include a placeholder-only .env.example if configuration is required.
4. Inspect install scripts before installing locked dependencies. Test the documented commands, audit dependencies and check the production build. Verify the demo in a browser on both desktop and mobile.
5. For an approved public project, use a signed-in GitHub CLI. From its reviewed local Git repository, with a clean main branch and no origin, run the following after setting the shell variables.

```sh
gh repo create "smeyrambekkyzy-crypto/$slug" --public --source=. --remote=origin --description "$description" --push
gh repo edit "smeyrambekkyzy-crypto/$slug" --add-topic "$topic"
```

6. Add one record per distinct project to projects.json. Use a stable source URL and set demo to null until a public deployment is verified. Remove stale demo URLs. Omit forks, duplicates, exercises and private sources.
7. Run `python3 render.py` in this directory. Review README.md and assets/stats.svg, then commit the changes. The Refresh portfolio workflow also regenerates both files on main when the registry changes. If branch rules prevent bot commits, include generated files in your pull request.
