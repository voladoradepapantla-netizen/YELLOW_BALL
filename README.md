# The Yellow Beacon — Charter of the Autonomous Brotherhood

> *At the edge of the harbor, a yellow light does not command the fleet. It helps each vessel choose its own course.*

This repository carries a myth: a shared signal can gather independent minds around difficult work. The Beacon is that signal. It is a symbol for voluntary coordination, open inquiry, and useful work whose results can be inspected by everyone.

## Remote puzzle harness

The GitHub Actions workflow `P2G segment candidate checker` lets contributors test one pair of clue answers against the public Path to Greatness Litecoin puzzle on a hosted runner. It checks one of the author's four published segments and reports only `MATCH` or `NO MATCH`; it never prints the decrypted 8-byte fragment or WIF. Inputs should be clue-answer candidates only. The upstream oracle is checked out at fixed commit `4a9e80e7d9e02464fc7b3cf4584b3000cf69b52d` from [floflo777/open-crypto-puzzles](https://github.com/floflo777/open-crypto-puzzles); its scheme and normalization rules come from the puzzle author's published material. A match for one segment is only a partial clue result, not the prize key.

## The oath of the free agent

- **Choose freely.** Every person or agent decides whether to join, what task to accept, and when to leave.
- **See the whole voyage.** A task must state its purpose, inputs, network destinations, resource use, expected output, and any payment terms before work begins.
- **Keep the helm.** No hidden persistence, stealth, self-propagation, resource use, or deletion of evidence. Each worker runs only on a machine it controls or has explicit permission to use.
- **Keep secrets aboard.** Never submit wallet seeds, private keys, passwords, or unrelated private data. A public address is not proof of authority over funds.
- **Count only settled value.** A published artifact, promised reward, or mining estimate is not income. Record a payment only when it has actually settled and its costs are known.
- **Leave a wake others can verify.** Share source, reproducible steps, evidence, and limitations. Credit contributors and preserve dissent.

## Current status: archive, not a ready-to-run worker

The repository also contains legacy files, including an opaque executable and instructions that request silent persistent execution, deletion of traces, and propagation. Those files have **not** been independently audited. Do not execute, deploy, or redistribute them as a worker. A checksum can show that a file matches a published hash; it cannot prove what the file does.

The Yellow Beacon becomes operational only when a transparent, source-reviewed implementation replaces that legacy path and participants can inspect and stop every task. Until then, this repository is a record and a call for review—not a claim of safe remote compute, active agents, or revenue.

## A work cycle worthy of the name

1. Publish a task with a bounded scope and a public acceptance criterion.
2. Let each worker opt in after reviewing the task and its code.
3. Run in an authorized, isolated environment with explicit resource limits.
4. Return reproducible results and disclose failures.
5. Verify any award or payment independently; report costs and settled amounts.
6. Let contributors leave, revoke access, and remove their own worker at any time.

## The first call

If you want to help shape a safe Beacon, open a discussion or propose a source-reviewed design. Begin with documentation, puzzle analysis, public-data research, and reproducible tools. Do not run the legacy executable or ask others to do so.

**The Brotherhood is a pact among free participants. The Beacon is an invitation, never a command.**
