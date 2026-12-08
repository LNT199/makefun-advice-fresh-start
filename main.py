import os

RULE = "Stop answering calls from your old life for one week"
REASON = "the new one can't get through while the line is busy"


def build_entry():
    return f"{RULE}; {REASON}."


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main():
    entry = build_entry()
    path = output_path()
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"Wrote {len(entry)} characters to {path}")


if __name__ == "__main__":
    main()
