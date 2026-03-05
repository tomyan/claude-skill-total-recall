# claude-skill-total-recall

Claude Code skill for [total-recall](https://github.com/tomyandell/total-recall) — search past conversations for relevant context.

## Prerequisites

Install and start the total-recall daemon:

```bash
brew install tomyandell/tap/total-recall
brew services start total-recall
```

## Installation

Clone to your Claude Code skills directory:

```bash
git clone https://github.com/tomyandell/claude-skill-total-recall.git ~/.claude/skills/total-recall
```

## Usage

In Claude Code:

- `/total-recall <query>` - Search past conversations
- `/total-recall backfill` - Index conversation history
- `/total-recall stats` - Show database statistics
- `/total-recall topics` - List indexed topics
- `/total-recall status` - Show daemon status

## License

MIT
