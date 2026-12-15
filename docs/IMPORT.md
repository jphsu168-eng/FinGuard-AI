# V1.0 source provenance

The public repository started with its own signed initialization commit. The migration preserves that root, then replays both earlier local snapshots, in order, without squashing them. The different parents and GitHub-generated metadata change the commit IDs. The original tree IDs match exactly, including the first CSV line endings. The integration commit restores the GitHub Python ignore rules alongside project exclusions and replaces the placeholder README and license.

| Stage | Original commit | Public commit | Verified Git tree |
|---|---|---|---|
| Repository initialization | GitHub | [aaf0a98](https://github.com/jphsu168-eng/FinGuard-AI/commit/aaf0a980b97a6bd974f1d89192a37d4c5df0b133) | e7385c0c8d5e233292452dc634851ca18e9c5da9 |
| Investigation workflow | a871ed399a31bbda35fceee33d0d3a4607892572 | [c3bdc4e](https://github.com/jphsu168-eng/FinGuard-AI/commit/c3bdc4e27a0824cc0f19fc61de2809fb3f1d99f8) | 1f2a0e2e957d2b3944653b28adc4c6a2c5d7aa1a |
| CSV normalization | d6de6cbcb3b13836bba527d1693c760ab5e6c83a | [095c49b](https://github.com/jphsu168-eng/FinGuard-AI/commit/095c49b8d8017c9b142437fd579ecf8ec240c6da) | 29d88b11ea85adbfdd38c73e3b2e304e2ebad500 |

The two original commit objects are preserved below as literal text, each ending in a single newline. Their trees are reachable from main. The local archive tag retains the original lineage. Only main in this repository is authoritative for new work.

## Original commit objects

```text
tree 1f2a0e2e957d2b3944653b28adc4c6a2c5d7aa1a
author FinGuard AI Assistant <assistant@localhost> 1797309919 -0500
committer FinGuard AI Assistant <assistant@localhost> 1797309919 -0500

Build the local synthetic banking investigation workflow and evaluate three detectors
```

```text
tree 29d88b11ea85adbfdd38c73e3b2e304e2ebad500
parent a871ed399a31bbda35fceee33d0d3a4607892572
author FinGuard AI Assistant <assistant@localhost> 1797309931 -0500
committer FinGuard AI Assistant <assistant@localhost> 1797309931 -0500

Normalize research CSV line endings for reproducible Git checks
```

For an independent check, pass the bytes of each text block to git hash-object -t commit --stdin and compare the result with the original column above. No history rewrite or alternate project is needed.
