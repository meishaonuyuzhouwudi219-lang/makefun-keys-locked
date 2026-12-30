from pathlib import Path

SENTENCE = "At 7:42 I locked myself inside, Dana, because for six years you've said 'just a minute' and left me waiting, so now you wait outside."


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(SENTENCE.encode("utf-8"))


if __name__ == "__main__":
    main()
