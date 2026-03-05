#!/usr/bin/env python3
"""CLI for total-recall skill - calls daemon API."""

import sys
from pathlib import Path

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from client import search, stats, topics, backfill, health, status, DaemonError


def format_search_results(results: dict) -> str:
    """Format search results for Claude."""
    ideas = results.get("ideas", [])
    if not ideas:
        return "No results found."

    lines = []
    for idea in ideas:
        intent = idea.get("intent", "idea")
        content = idea.get("content", "")
        lines.append(f"- **{intent}**: {content}")

        if idea.get("topic"):
            lines.append(f"  _(topic: {idea['topic']})_")
        if idea.get("session"):
            lines.append(f"  _(session: {idea['session']})_")
        lines.append("")

    return "\n".join(lines)


def format_stats(data: dict) -> str:
    """Format stats for Claude."""
    lines = [
        f"**Ideas**: {data.get('ideas', 0)}",
        f"**Topics**: {data.get('topics', 0)}",
        f"**Spans**: {data.get('spans', 0)}",
        f"**Sessions**: {data.get('sessions', 0)}",
    ]
    if data.get("cache"):
        lines.append(f"**Cache size**: {data['cache'].get('size', 0)}")
    return "\n".join(lines)


def format_topics(data: dict) -> str:
    """Format topics list for Claude."""
    topic_list = data.get("topics", [])
    if not topic_list:
        return "No topics indexed yet."

    lines = []
    for topic in topic_list:
        line = f"- **{topic.get('name', 'Unknown')}**"
        if topic.get("idea_count"):
            line += f" ({topic['idea_count']} ideas)"
        lines.append(line)
    return "\n".join(lines)


def format_status(data: dict) -> str:
    """Format status for Claude."""
    watcher = data.get("watcher", {})
    queue = data.get("queue", {})

    lines = [
        f"**Daemon**: {data.get('status', 'unknown')}",
        f"**Watcher**: {'running' if watcher.get('running') else 'stopped'}",
        f"**Queue**: {queue.get('pending', 0)} pending",
    ]
    return "\n".join(lines)


def main():
    if len(sys.argv) < 2:
        print("Usage: cli.py <command> [args]")
        print("Commands: search, stats, topics, backfill, health, status")
        sys.exit(1)

    command = sys.argv[1]

    try:
        if command == "search":
            query = " ".join(sys.argv[2:]) if len(sys.argv) > 2 else ""
            if not query:
                print("Usage: cli.py search <query>")
                sys.exit(1)
            result = search(query)
            print(format_search_results(result))

        elif command == "stats":
            result = stats()
            print(format_stats(result))

        elif command == "topics":
            result = topics()
            print(format_topics(result))

        elif command == "backfill":
            all_sessions = "--all" in sys.argv
            result = backfill(all_sessions=all_sessions)
            print(f"Backfill: {result.get('message', 'ok')}")

        elif command == "health":
            result = health()
            print(f"Daemon: {result.get('status', 'unknown')}")

        elif command == "status":
            result = status()
            print(format_status(result))

        else:
            print(f"Unknown command: {command}")
            sys.exit(1)

    except DaemonError as e:
        print(f"Error: {e}")
        print("\nIs the total-recall daemon running?")
        print("  brew services start total-recall")
        sys.exit(1)


if __name__ == "__main__":
    main()
