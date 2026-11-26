import os
from pathlib import Path

# Elevator's humorous one-liner within 120 characters
LINE: str = "Relax, that buzzer wasn't the weight limit. I just didn't want that guy in here either."


def write_entry(dest: Path, content: str) -> None:
    try:
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(content, encoding="utf-8")
    except Exception:
        pass


def main() -> None:
    # Print the line to stdout
    print(LINE)

    text = f"{LINE}\n"

    # Write to custom environment path if provided
    env_path = os.environ.get("ENTRY_OUTPUT")
    if env_path:
        p = Path(env_path)
        if p.is_dir() or env_path.endswith(("/", "\\")):
            p = p / "entry.txt"
        write_entry(p, text)

    # Write to standard root output path
    write_entry(Path("/output/entry.txt"), text)

    # Attempt to write to local relative output path
    write_entry(Path("output/entry.txt"), text)


if __name__ == "__main__":
    main()
