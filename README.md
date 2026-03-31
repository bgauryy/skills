# Skills

A collection of AI agent skills for Cursor, Claude Code, and Codex — built for research, experimentation, and fun.

Each skill is a self-contained `SKILL.md` file that gives an AI coding agent specialized capabilities, workflows, or domain knowledge. Drop a skill into your agent's skill directory and it just works.

## Available Skills

| Skill | Description |
|---|---|
| [security-axios](skills/security-axios/) | Scan your entire Mac for the **axios npm supply-chain attack** (2026-03-31). Detects compromised versions (`axios@1.14.1`, `axios@0.30.4`), the malicious `plain-crypto-js@4.2.1` dependency, related campaign packages, macOS RAT IOCs with SHA256 verification, and launch persistence. Generates a full HTML threat report. |

## Usage

1. Clone this repo (or copy individual skill folders).
2. Point your agent's skill config to the skill's `SKILL.md` path.
3. Invoke the skill by name or trigger phrase — the agent handles the rest.

Skills work with **Cursor**, **Claude Code (claude code)**, and **Codex**.

## Structure

```
skills/
└── <skill-name>/
    ├── SKILL.md          # Skill definition — the agent reads this
    └── scripts/          # Supporting code (if any)
```

## Contributing

PRs welcome. To add a skill, create a new folder under `skills/` with a `SKILL.md` following the existing format.

## License

MIT
