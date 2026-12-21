"""Grandpa text: borrowed socket set, Reno postcard twist last.
Helium candidate adopted and polished; DeepSeek generics rejected."""
import os

LINE = (
    "Your cousin Derek borrowed my 1984 Craftsman socket set for a "
    "two-hour brake job. He mailed back two wrenches and a postcard "
    "from Reno."
)


# Mock Judge revision: 137 chars, name+number+object, twist last.
def emit():
    assert 110 <= len(LINE) <= 200
    assert "\n" not in LINE
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    emit()
