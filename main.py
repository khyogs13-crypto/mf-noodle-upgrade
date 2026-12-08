#!/usr/bin/env python3
"""One Packet, One Genius Upgrade.

Writes a single vivid sentence naming the best real-world upgrade that
turns a packet of instant noodles into a restaurant-grade bowl, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The upgrade: bloom the seasoning packet in sizzling garlic butter, then
loosen it with starchy noodle water. Blooming the flavour base in fat
unlocks aroma the way dissolving it in water never does, and the starchy
water emulsifies the broth so it turns glossy and clings to the noodles
instead of pooling at the bottom of the bowl. A home cook can do it
tonight with a knob of butter, a clove of garlic and the water the
noodles already cooked in.
"""

import os
import sys

SENTENCE = (
    "Bloom the seasoning packet in sizzling garlic butter, then loosen it "
    "with a ladle of starchy noodle water until the broth turns glossy, "
    "golden and clings to every strand."
)


def main() -> int:
    if len(SENTENCE) > 180:
        print(f"entry too long: {len(SENTENCE)} characters", file=sys.stderr)
        return 1
    if not SENTENCE.strip():
        print("entry is empty", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE)
    print(f"wrote {len(SENTENCE)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
