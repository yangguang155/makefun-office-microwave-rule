"""One polite rule for the shared office microwave.

The bounty asks for a single short rule, the kind of thing somebody
would tape to the microwave door after one too many lunchtime
incidents, and it has to land in one line. The joke I went for is
contrast: the wording stays impeccably, almost ceremonially courteous
-- "Dear colleague" -- while the complaint underneath is oddly
specific, naming the exact offence (a burrito abandoned at 12:17,
beeping eleven times and counting) rather than vaguely asking people
to be considerate. Politeness that precise is its own kind of threat,
which is where the closing promotion warning comes in: collect your
lunch, or it starts managing the office.

Running this module simply writes that one line to ``entry.txt`` in
the output directory (see ``main`` below).
"""

import os

ENTRY = (
    "Dear colleague, your burrito finished at 12:17 and has beeped "
    "eleven times since. 'Where is my human?' it asks. Please collect "
    "it before we promote it to office manager."
)


def output_path():
    """Work out where ``entry.txt`` should go.

    The judging harness points ``MAKEFUN_OUTPUT_DIR`` at the folder it
    collects results from; when the variable is unset we fall back to
    ``/output``, which is where that harness mounts its volume.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main():
    # Validation note: the entry must stay exactly one line of 169
    # characters with no trailing newline, so guard both properties
    # here rather than trusting the literal above to never drift.
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY) == 169, f"entry must be 169 chars, got {len(ENTRY)}"

    target = output_path()
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        # Local fallback: /output is not writable outside the harness,
        # so drop entry.txt in the current directory instead. The
        # content is identical either way -- only the location moves.
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)


if __name__ == "__main__":
    main()
