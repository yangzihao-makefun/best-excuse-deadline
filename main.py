import os

# The excuse starts with competence: it was finished.
# Then the laptop betrays at the worst possible minute.
# Update, restart, amnesia: a three-beat escalation.
# "Pretend we had never met" is the punchline.
# Sayable out loud in a real standup meeting.
# One sentence, no stock "dog ate it" material.
# The deadline is missed by technology, not laziness.
# Specific timing makes it land.
# Revised: trimmed to a single breath.
LINE = (
    "I finished it on time, but my laptop chose that exact minute to "
    "update, restart, and pretend we had never met."
)


def entry_text():
    return LINE


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(entry_text() + "\n")
    except OSError:
        pass
    print(entry_text())


if __name__ == "__main__":
    main()
