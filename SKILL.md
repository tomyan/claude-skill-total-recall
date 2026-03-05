---
context: fork
name: total-recall
description: Search past conversations for relevant context
allowed-tools:
  - Bash(python3 ~/.claude/skills/total-recall/src/cli.py :*)
---

# Memory Retrieval Skill

Searches past conversations for relevant ideas, decisions, and context using semantic vector search.

## Prerequisites

The total-recall daemon must be running:

```bash
brew install tomyandell/tap/total-recall
brew services start total-recall
```

## Invocation

- `/total-recall <query>` - Search past conversations
- `/total-recall backfill` - Index all conversation history
- `/total-recall stats` - Show database statistics
- `/total-recall topics` - List indexed topics
- `/total-recall status` - Show daemon status

Examples:
- `/total-recall LoRa range testing`
- `/total-recall decisions about relay ratings`
- `/total-recall what did we decide about the cartridge design`

## Instructions

### Search: `/total-recall <query>`

```bash
python3 ~/.claude/skills/total-recall/src/cli.py search "<query>"
```

Present results grouped by topic, showing the most relevant ideas first.

### Backfill: `/total-recall backfill`

```bash
python3 ~/.claude/skills/total-recall/src/cli.py backfill --all
```

### Stats: `/total-recall stats`

```bash
python3 ~/.claude/skills/total-recall/src/cli.py stats
```

### Topics: `/total-recall topics`

```bash
python3 ~/.claude/skills/total-recall/src/cli.py topics
```

### Status: `/total-recall status`

```bash
python3 ~/.claude/skills/total-recall/src/cli.py status
```
