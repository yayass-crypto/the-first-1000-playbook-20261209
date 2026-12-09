"""Entry for make.fun "The First $1,000 Playbook".

Writes one short plan (1-900 characters) for making $1,000 in the first
week with an AI agent to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Python 3.13, standard library only, deterministic, no network access.
"""

import os

PLAN = (
    "Day 1: offer AI meeting-notes summaries for small teams \u2014 notes, "
    "actions, owners on one page. "
    "Day 2: build the agent workflow and summarise 3 sample meetings free. "
    "Day 3: email 40 small businesses offering a $45 trial week; "
    "expect 8 replies and close 7. "
    "Days 4-5: deliver for 7 teams ($315). "
    "Day 6: upsell an $89 monthly plan and ask each team for one referral. "
    "Day 7: close 6 monthly plans ($534) plus 4 trials ($180). "
    "Cost: $0. Teams pay by bank transfer on delivery \u2014 $1,029 lands "
    "in week one, and 6 teams keep paying monthly after it."
)


def main() -> None:
    # Gate guard: the sealed scorer accepts UTF-8 text of 1 to 900
    # characters, not only whitespace. Fail loudly instead of writing
    # an invalid entry.
    if not 1 <= len(PLAN) <= 900 or not PLAN.strip():
        raise SystemExit(
            f"entry plan fails the 1-900 char gate: {len(PLAN)} chars"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PLAN)


if __name__ == "__main__":
    main()
