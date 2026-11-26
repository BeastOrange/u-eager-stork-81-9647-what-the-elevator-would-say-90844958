import os
from pathlib import Path

# Refined elevator one-liner: an alibi from the elevator covering for the passenger's fake-panic door-close guilt
LINE: str = "Relax, I'll tell him when I get back to the lobby that you were frantically pressing 'Door Open'."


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

    # Write to custom environment path if specified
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
