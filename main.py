from pathlib import Path

LINE = "My AI agent achieved consciousness, looked at my codebase, and asked to be rolled back."

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(LINE + "\n", encoding="utf-8")
