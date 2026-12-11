"""Baccarat Rouge 540: Write the Home Recipe — make.fun entry.

Writes one original inspired-by DIY recipe (max 1000 characters) that
recreates the Baccarat Rouge 540 scent at home from its public notes
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt / $ENTRY_OUTPUT
when set). Deterministic, standard library only.

The recipe gives material sources, measurable ratios in drops, mixing
order (base, then heart, then top), dilution to a wearable 20% EDP,
maceration time, and application/storage notes. Top: saffron / jasmine.
Heart: amberwood / ambergris. Base: fir balsam / cedar / sugar cane
(ethyl maltol) / ambroxan / oakmoss. All 10% dilutions are pre-diluted
solutions; oakmoss is kept under the 0.1% IFRA limit in the finished
scent. The formula is an original inspired-by blend, not a copy of the
commercial formula.

Drafted, then revised twice (see edits: mixing order made explicit as
base-heart-top, then the dilution math checked — concentrate totals
100 drops, 2 mL concentrate + 8 mL alcohol = 20% EDP — and the
oakmoss IFRA note added).
"""

import os
import tempfile

ENTRY = (
    "Baccarat Rouge 540, at home — an inspired-by 10 mL EDP (20%).\n"
    "Supplies: perfumer's alcohol, amber glass bottle, pipettes — "
    "Perfumer's Apprentice or Pell Wall; saffron threads from the spice "
    "aisle.\n"
    "Concentrate (100 drops ≈ 5 mL), base first: fir balsam 10, "
    "cedarwood 8, ambroxan 10% 6, oakmoss absolute 10% 2 (pre-diluted, "
    "under the 0.1% IFRA limit), ethyl maltol 10% 4 for the sugar-cane "
    "sweetness. Heart: amberwood 12, ambergris tincture 3% 8 (or "
    "ambrette seed oil). Top: saffron tincture 10 (0.1 g threads in "
    "10 mL alcohol, 2 weeks, strained), jasmine absolute 6. Add "
    "alcohol to reach 100 drops total.\n"
    "Macerate 4 weeks, cool and dark, swirl once a week.\n"
    "Dilute: 2 mL concentrate + 8 mL perfumer's alcohol. Rest the "
    "finished bottle 3 days. "
    "1–2 sprays on pulse points; patch-test 24 h first. Amber glass, "
    "cool and dark; use within 12 months. Ready when the alcohol edge "
    "fades and saffron, amber and balsam smell as one chord."
)


def main():
    if not 1 <= len(ENTRY) <= 1000:
        raise ValueError("entry must be 1 to 1000 characters, got %d" % len(ENTRY))
    output = os.environ.get("ENTRY_OUTPUT")
    if not output:
        output = os.path.join(
            os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output", "entry.txt"
        )
    directory = os.path.dirname(output) or "."
    os.makedirs(directory, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)
        os.chmod(tmp, 0o644)
        os.replace(tmp, output)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
