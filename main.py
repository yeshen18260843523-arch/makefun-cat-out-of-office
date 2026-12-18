"""A cat's out-of-office reply, dictated from the warmest chair in the house."""

from pathlib import Path

sunbeam_deputy = "the sunbeam"
counter_policy = "knocked off the counter in order of arrival"


def compose_autoreply() -> str:
    # The cat delegates twice: warmth handles presence, gravity handles mail.
    return (
        f"Out of office until my human returns: my assistant is {sunbeam_deputy}, "
        f"and all urgent matters will be {counter_policy}."
    )


if __name__ == "__main__":
    reply = compose_autoreply()
    assert len(reply) <= 160 and "sunbeam" in reply and reply.endswith("arrival.")
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(reply, encoding="utf-8")
    print(reply)
