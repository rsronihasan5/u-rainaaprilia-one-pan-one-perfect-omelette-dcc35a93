#!/usr/bin/env python3
"""One Pan, One Perfect Omelette — make.fun program/v1 entry.

Writes one complete omelette recipe as plain text to /output/entry.txt.
Stdlib only, deterministic: the same bytes on every run.
"""
import os
import sys
from pathlib import Path

ENTRY = """CHEDDAR & MUSHROOM OMELETTE — 20cm pan, 6 min.
NEED: 3 large eggs, 1 tbsp water, 1/4 tsp salt, pinch of pepper, 15g butter, 40g cheddar, grated, 3 mushrooms, sliced, 1 tbsp chives.
1. Whisk eggs, water, salt, pepper 20 sec till pale gold.
2. Melt butter on medium heat 30 sec till foaming; fry mushrooms 1 min till golden; set aside.
3. Pour in eggs; stir slowly 20 sec, pulling edges to centre, till soft curds.
4. Stop; cook 30 sec till top is just set but glossy; scatter mushrooms and cheddar over one half.
5. Fold empty half over; slide onto a warm plate. Scatter chives; rest 30 sec — inside finishes creamy.
VARIATIONS: Smoky tomato — swap mushrooms for 4 halved cherry tomatoes + pinch smoked paprika. Kimchi melt — swap mushrooms for 2 tbsp chopped kimchi (squeezed dry) + 1 tsp sesame seeds.
TIPS: 1) Pull pan off heat while top still looks wet — it sets in 30 sec. 2) Medium heat only; high heat browns eggs before they set. 3) Use a warm plate so it stays golden, never sweaty."""

# The gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters,
# not only white space. Validate inside the program and fail loudly.
if not (1 <= len(ENTRY) <= 1000):
    print(f"entry length {len(ENTRY)} chars is outside the 1-1000 gate", file=sys.stderr)
    sys.exit(1)
if not ENTRY.strip():
    print("entry is only white space", file=sys.stderr)
    sys.exit(1)

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
out_path = out_dir / "entry.txt"
out_path.write_text(ENTRY, encoding="utf-8")
# Read the file back and verify byte-for-byte: a truncated or partially
# flushed write must fail loudly, never ship silently.
if out_path.read_bytes() != ENTRY.encode("utf-8"):
    print("read-back mismatch: entry.txt does not match the entry", file=sys.stderr)
    sys.exit(1)
# Validate the on-disk content against the gate too, not just against memory.
written_text = out_path.read_text(encoding="utf-8")
if not (1 <= len(written_text) <= 1000) or not written_text.strip():
    print("read-back gate check failed", file=sys.stderr)
    sys.exit(1)
print(f"wrote {out_path} ({len(ENTRY)} chars)")
