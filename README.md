# agent-skills

A collection of Agent Skills for Claude.

## Skills

| Skill | Description |
| --- | --- |
| [`swiss-deck`](skills/swiss-deck/SKILL.md) | Swiss-style HTML slide decks, reports, landing pages, dashboards and one-pagers. |

## Installation

### Claude Code (plugin marketplace)

This repo is a Claude Code plugin marketplace. Inside Claude Code, run:

```
/plugin marketplace add hungtran122/agent-skills
/plugin install swiss-deck@hungtran-skills
```

Restart Claude Code if prompted. The skill is then picked up automatically when relevant, or you can ask for it by name.

To pull later updates:

```
/plugin marketplace update hungtran-skills
```

### Claude Code (manual copy)

Copy a skill folder into your personal skills directory (available in every project):

```bash
git clone https://github.com/hungtran122/agent-skills.git
mkdir -p ~/.claude/skills
cp -r agent-skills/skills/swiss-deck ~/.claude/skills/
```

Or into a single project's `.claude/skills/` directory to scope it to that project.

### Claude.ai / Claude Desktop

1. Zip the skill folder: `cd skills && zip -r swiss-deck.zip swiss-deck`
2. In Claude, go to **Settings → Capabilities → Skills** and upload `swiss-deck.zip`.
