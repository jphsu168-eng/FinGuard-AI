# Free static deployment

The single official repository is [jphsu168-eng/FinGuard-AI](https://github.com/jphsu168-eng/FinGuard-AI). Use main for development and gh-pages only for the generated website. Publishing the site is a separate administrative action. A prepared branch alone does not establish that the site is live.

## Build and validate

From a clean checkout of the approved main commit, choose a fresh ignored directory.

```sh
python3 scripts/build_demo.py site/release
node tests/demo.test.js site/release
```

The builder trains and evaluates the bundled detector on newly generated synthetic records in a temporary directory. It selects eight development alerts and embeds their original, hash-checked reports. The performance panel describes all 200 held-out customers. The deployment directory contains only index.html, LICENSE.txt and .nojekyll. Its root must never include a checkout, SQLite database, test predictions, labels, private data or review journals.

There is no app server or cloud inference. The HTML uses a restrictive content security policy. Review forms use a fixed fictional alias and predefined rationales. Choices live in session storage for the tab. Downloads stay with the visitor. The hosting provider still handles ordinary web requests. Never enter sensitive information, including in search.

## Activation and maintenance

1. Verify that the gh-pages branch contains exactly the three files above and that its release message identifies the reviewed source commit.
2. Open [repository Pages settings](https://github.com/jphsu168-eng/FinGuard-AI/settings/pages). Under **Build and deployment**, select **Deploy from a branch**, then **gh-pages** and **/ (root)**. Save. No custom domain, paid runner, third-party host or token is required.
3. Check the Pages deployment job. Once it succeeds, open the [expected site address](https://jphsu168-eng.github.io/FinGuard-AI/) in a private browser window. Confirm eight alerts, open ALT-00398, inspect an April payment, request evidence, then inspect Audit. Confirm fresh sessions start with pending cases.
4. Only after a successful live check, label the address as live in the README. For later releases, rebuild from an approved main commit, verify the allowlist and append a new deployment commit on gh-pages. Roll back by restoring a known good tree in a new commit. Never force-push.

[GitHub Pages publishing documentation](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site) describes branch deployment for public repositories on GitHub Free. This is a synthetic portfolio demonstration. Do not use it for real banking workflows.
