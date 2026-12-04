# 04 — Rules and config: the conditional layer

[Week 11 index](README.md) | [Previous: Skills](03-skills.md) | [Next: Prompt craft](05-prompt-craft.md)

## The three containers, precisely

Chapter 3 gave the rough split; here is the precise model used by this workspace's tooling:

- **`AGENTS.md`** — always loaded. Standing contract.
- **`.agents/rules/*.md`** (and tool-specific rules like `.cursor/rules/*.mdc`) — loaded when
  their condition matches, or always-on if marked so. Conditional constraints.
- **`.agents/skills/*/SKILL.md`** — loaded on description match. Procedures.

A **rule** sits between the other two: shorter than a skill (usually a paragraph or a small
checklist), more conditional than AGENTS.md. Its trigger is often a *path* ("when editing
`*.kts` files") or a *topic* ("when committing").

```text
┌──────────────────────────────┐                       ┌──────────────────────────────┐
│ ALWAYS IN CONTEXT            │                       │ LOADED ON DEMAND             │
│ AGENTS.md +                  │                       │ .agents/rules/*.md           │
│ tool rules                   │                       │ SKILL.md procedures          │
└──────────────────────────────┘  condition            └──────────────────────────────┘
                                  or task match


```

## Anatomy of a rule

```text
rule: no-ai-git-coauthors
scope: when creating commits or pull requests

- Never add Co-authored-by trailers for AI agents.
- Author and committer must be the human git identity only.
- Before push, verify: git log -1 --format=%B has no agent trailer.
```

Three parts: **name** (what it guards), **scope** (when it applies), **the rule itself**
(usually imperative + a verification step). The verification step matters — a rule the agent
can *check* is enforceable; a rule it can only *intend* is decorative.

## Always-on vs on-demand

| Mode | Use for | Cost |
|---|---|---|
| **Always-on** | rules that must hold for every action (commit attribution, no IDE errors, safety) | context spent every session |
| **On-demand / scoped** | rules tied to files, commands or topics | near zero until relevant |

The failure mode in both directions: too many always-on rules drown the important ones (the
agent starts ignoring all of them); too many scoped rules never fire when needed. A practical
budget: AGENTS.md + a handful of always-on rules; everything else scoped or a skill.

```text
                  ┌──────────────────────┐
                  │ always in context    │
                  │ every session        │
                  │ costs attention      │
                  └───────────┬──────────┘
                              │ every session
                  ┌───────────┴──────────┐
                  │ fires when its       │
                  │ condition matches    │
                  │ conditional          │
                  └───────────┬──────────┘
                              │ condition met
                  ┌───────────┴──────────┐
                  │ loads when the       │
                  │ description matches  │
                  │ the task             │
                  └───────────┬──────────┘
                              │ task matches
                  ┌───────────┴──────────┐
                  │ only if the agent    │
                  │ chooses to read      │
                  │ deep reference       │
                  └──────────────────────┘



```

## Permissions and gates are config too

Beyond markdown, agentic repos configure **what the agent may do without asking**:

- allowed commands (read-only by default; writes/commands gated)
- protected paths (secrets, `dist/` wheels, firmware binaries)
- required approvals (push, flash, delete, publish)

These live in tool config files (`.devin/config.json`, IDE settings, CI checks) — the Week 10
"gates" concept made mechanical. A gate in AGENTS.md says "ask first"; a gate in config
*enforces* it. Defense in depth: write the rule in AGENTS.md AND enforce it in config where
the tool supports it.

## The Hermes connection (preview)

Chapter 6 introduces the test harness — and rules feed it directly. A rule like "IDE
 diagnostics must be clean on edited files" becomes a *check* the harness can run
(`cargo check`, `tsc --noEmit`, lint). Rules that are phrased as verifiable conditions are the
ones a harness can enforce automatically; rules that are vibes cannot.

**Design habit:** when you write a rule, ask "could a script check this?" If yes, phrase it so
the script can. That single habit turns your rulebook into a test suite.

## Check yourself

1. Put each in its container: "commit messages need no AI trailers" / "how to sync wheels to
   three tracks" / "when editing Rust, run cargo check".
2. Why is a scoped rule cheaper than an always-on rule — and when is always-on still right?
3. A rule says "write clean code". Rewrite it as something a harness could verify.
