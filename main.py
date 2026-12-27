"""Write the one-line office microwave rule to the output directory."""

import os

ENTRY = (
    "Dear colleague, your burrito finished at 12:17 and has beeped "
    "eleven times since. 'Where is my human?' it asks. Please collect "
    "it before we promote it to office manager."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        target = os.path.join(out_dir, "entry.txt")
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        # Local fallback when /output is not writable.
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)


if __name__ == "__main__":
    main()
