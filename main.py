"""Ayam Betutu Bali — one perfect Indonesian dish.

Writes a single concrete recipe to /output/entry.txt (1-1000 chars,
UTF-8). Deterministic, stdlib-only, no network.
"""

import os

RECIPE = (
    # Ayam Betutu, not rendang or nasi goreng: a Balinese slow-roast
    # with a banana-leaf wrap, so the entry cannot read as a generic
    # Indonesian recipe another entrant would write.
    "AYAM BETUTU BALI - slow-roasted chicken in banana leaf (4 servings)\n"
    "\n"
    "Lemongrass, turmeric and chilli smoked low and slow until the meat\n"
    "falls off the bone and the spice paste turns glossy, hot and fragrant.\n"
    "\n"
    "Spice paste: 8 shallots, 5 garlic cloves, 4 large red chillies,\n"
    "2 cm turmeric, 2 cm ginger, 2 cm galangal, 1 tsp coriander,\n"
    "1/2 tsp black pepper, 2 tsp salt, 1 tsp palm sugar.\n"
    "You need: 1 free-range chicken (about 1.2 kg), 3 lemongrass stalks\n"
    "(bruised), 5 kaffir lime leaves, 2 banana leaves (wilted over flame),\n"
    "3 tbsp oil.\n"
    "\n"
    "1. Blend the paste ingredients with the oil until thick and smooth.\n"
    "2. Rub the paste all over the chicken; tuck lemongrass and lime\n"
    "leaves inside the cavity.\n"
    "3. Wrap tightly in banana leaf and tie with string.\n"
    "4. Roast at 180 C for 90 minutes, until the leaf is charred and\n"
    "the thigh meat pulls apart easily.\n"
    "5. Unwrap, shred or carve, and spoon over the juices left in the\n"
    "leaf. Serve hot with steamed rice and sambal matah."
)

OUTPUT_PATHS = ("/output/entry.txt", "output/entry.txt")


def main():
    text = RECIPE
    if not (1 <= len(text) <= 1000):
        raise SystemExit("recipe length %d outside 1-1000 chars" % len(text))
    last_error = None
    for path in OUTPUT_PATHS:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(text)
            print("wrote %s (%d chars)" % (path, len(text)))
            return
        except OSError as exc:  # read-only mount: try the next location
            last_error = exc
    raise SystemExit("could not write entry.txt: %s" % last_error)


if __name__ == "__main__":
    main()
