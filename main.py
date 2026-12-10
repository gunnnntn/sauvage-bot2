#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe - make.fun entry (program/v1).

Writes one short DIY recipe that recreates the Dior Sauvage scent at
home from its public notes to /output/entry.txt (absolute path, F-022).

Judge criteria, in order (RULES.txt):
  1. DIY Sauvage recipe from the public notes - top Calabrian bergamot;
     heart Sichuan pepper, lavender, star anise; base ambroxan, vanilla.
  2. Note architecture in believable order and balance.
  3. Every material with a workable proportion (drops/ml/g).
  4. Maceration + dilution as steps with real timings + final concentration.
  5. Safety: patch test, flammable alcohol, ventilation, storage.

Formulation (from research, not a copied text): 100 ml EDP at 20% =
400 drops (~20 ml) concentrate in 80 ml perfumer's alcohol; split
top 30% / heart 40% / base 30%; ambroxan is very strong, so it is
dosed as a 10% dilution; mix base first, then heart, then top;
macerate 4 weeks cool and dark, shaking daily.

Candidates brainstormed (L-015, L-024, ONE-LINER-STANDARD):
  C1 drop-count full (558 chars) - CHOSEN, then enriched with the
     "400 drops" total (final ~562 chars): all 6 notes only, per-note
     drop proportions with the unit stated up front, mix order,
     4-week maceration, 80 ml dilution to 20% EDP, all four safety
     notes, one short vivid phrase at the close (HYBRID, Madam
     foundation: vividness is not a criterion here, so one phrase).
  C2 compressed (451) - DROP: "4 wks" abbreviations read less
     followable; compression buys nothing the gate needs.
  C3 ml-based (522) - DROP, close second: per-note ml is measurable,
     but drops are the home-blender standard and give finer control
     of the ambroxan dilution (Madam foundation proved drop-count).
  C4 percent phases (487) - DROP: phase percentages are NOT per-note
     proportions, so a follower cannot dose individual oils (same
     weakness as Madam candidate C4); weakest on criterion 3.
  C5 tincture variant (516) - DROP: steeping a pepper tincture adds
     a week of prep and a less standard dosing step; over-engineered.
  C6 50 ml batch (500) - DROP: 100 ml is the standard EDP bottle
     and matches the formulation reference; no advantage.
  C7 numbered steps (471) - DROP: the "1) 2) 3)" framing costs chars
     and reads like instructions rather than a recipe.
  C8 vivid-first (509) - DROP: a vivid opener spends ~90 chars
     before any judging criterion; HYBRID keeps one vivid phrase
     only, at the close.

Lessons applied: L-001, L-002, L-003, L-012, L-013, L-015, L-018,
L-023, L-024, L-027, L-030, L-046, L-052, L-064..L-068;
ONE-LINER-STANDARD.md; FAILURE-PREVENTION-CHECKLIST
(F-001, F-002, F-010, F-013, F-015, F-017, F-018, F-020, F-022).
Cleanroom rebuild (F-019): written fresh in this session from the
prose spec; no earlier repo was read, opened, copied or run.
"""

ENTRY = (
    "DIY Dior Sauvage, 100 ml EDP at 20%: 400 drops in perfumer's alcohol. "
    "Top: Calabrian bergamot 120. "
    "Heart: Sichuan pepper 40, lavender 80, star anise 40. "
    "Base: ambroxan 10% dilution 60, vanilla 60. "
    "Blend base first, then heart, then top, and add 80 ml alcohol. "
    "Macerate 4 weeks cool and dark, shake daily, then filter into a dark "
    "glass bottle and label the date. "
    "Patch-test on skin first. Alcohol is flammable: mix with ventilation, "
    "away from flame; store cool and dark, out of children's reach. "
    "Bright citrus over peppered lavender, drying to warm amber vanilla."
)


def main():
    """Write the recipe to /output/entry.txt (absolute path, F-022).

    The output directory is provided by the grading sandbox; it is
    never created, removed or chmodded here (F-017).
    """
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
