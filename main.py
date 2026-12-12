from pathlib import Path

OPENING = "Agents will outbuild humans by late 2027, yet humans will ship the better everyday apps"
REASON = "because only a person embarrassed by a cluttered home screen knows what to delete."


def main() -> None:
    sentence = f"{OPENING} {REASON}"
    assert 1 <= len(sentence) <= 180
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(sentence, encoding="utf-8")


if __name__ == "__main__":
    main()
