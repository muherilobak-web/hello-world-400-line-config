# Load-Bearing YAML — a one-line excuse, delivered with full ceremony.
import os

ENTRY = "I wrote 399 apology comments to keep the YAML load-bearing; line 400 prints 'hello world' before anyone asks why."


def main():
    # Strip stray whitespace so a padded env value does not create a
    # directory whose name literally contains leading/trailing spaces.
    output_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip() or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(entry_path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
