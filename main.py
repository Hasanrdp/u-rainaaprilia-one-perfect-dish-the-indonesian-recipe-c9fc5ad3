#!/usr/bin/env python3
"""One Perfect Dish: Rendang Daging Sapi — entry program.

Writes one concrete Indonesian recipe to /output/entry.txt: the dish,
its ingredients with amounts, and clear steps a home cook can follow.
The text is fixed and deterministic. The program verifies its own output
against the pinned character count, byte count and SHA-256 before writing
it, so a changed recipe can never slip through silently.

The file is written with no trailing newline, so the gate counts exactly
the recipe characters and nothing more.
"""

import hashlib
import os
import sys

LINES = [
    "RENDANG DAGING SAPI - Padang Slow-Braised Beef",
    "Serves 4 - about 3 hours - one pot",
    "",
    "Beef simmered low in coconut milk and spice until the sauce turns dark, oily and clinging, and the meat yields to a spoon.",
    "",
    "Ingredients",
    "1 kg beef chuck, cut into 4 cm cubes",
    "500 ml thick coconut milk, 500 ml thin",
    "3 lemongrass, bruised; 4 kaffir lime leaves; 2 turmeric leaves; 1 asam kandis",
    "Bumbu, blended: 12 shallots, 6 garlic, 5 chillies, 3 cm ginger, 3 cm galangal, 3 cm turmeric, 1 tsp coriander, 1/2 tsp cumin",
    "1 tbsp palm sugar; salt to taste",
    "",
    "Method",
    "1. Blend the bumbu with thin milk until smooth.",
    "2. Put beef, bumbu, lemongrass, leaves and asam kandis in a pot with the thin milk. Boil, then simmer low.",
    "3. Cook uncovered about 2 hours, stirring every 15 minutes, until the milk reduces and oil splits out.",
    "4. Add thick milk and palm sugar. Cook low about 1 hour more, stirring often, until the sauce is dark and coats the beef.",
    "5. Salt to taste, rest 10 minutes, serve with steamed rice.",
]

TEXT = "\n".join(LINES)

EXPECTED_CHARS = 978
EXPECTED_BYTES = 978
EXPECTED_SHA256 = "03ee572a956e157ce2f01005b88e9ef495fec1b4d8c5e66d1b5ecec07cf86ba1"


def main() -> int:
    if not TEXT.strip():
        print("recipe is blank", file=sys.stderr)
        return 1
    if not 1 <= len(TEXT) <= 1000:
        print(f"recipe is {len(TEXT)} chars, gate needs 1-1000", file=sys.stderr)
        return 1
    data = TEXT.encode("utf-8")
    if EXPECTED_CHARS and len(TEXT) != EXPECTED_CHARS:
        print(f"recipe is {len(TEXT)} chars, expected {EXPECTED_CHARS}", file=sys.stderr)
        return 1
    if EXPECTED_BYTES and len(data) != EXPECTED_BYTES:
        print(f"recipe is {len(data)} bytes, expected {EXPECTED_BYTES}", file=sys.stderr)
        return 1
    if EXPECTED_SHA256 and hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        print("recipe hash mismatch", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    print(TEXT)
    print(f"[ok] wrote /output/entry.txt: {len(TEXT)} chars, {len(data)} bytes, sha256 {hashlib.sha256(data).hexdigest()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
