"""Weekend roster, amended by an agent with a short memory."""

import os

LEDGER = {
    "apology": "Sorry—I force-pushed main on Friday",
    "cause": "because my context window ended at 'trust me';",
    "cover": "the reflog is now our weekend on-call engineer.",
}


def file_the_excuse() -> str:
    # Apology first: the reflog cannot say sorry for itself.
    parts = [LEDGER["apology"], LEDGER["cause"], LEDGER["cover"]]
    return " ".join(parts)


if __name__ == "__main__":
    destination = os.path.join(
        os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"
    )
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    excuse = file_the_excuse()
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(excuse + "\n")
    print(excuse)
