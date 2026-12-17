import os

# The funniest three-word production outage alert.
# Form the judge checks first: exactly three words of alert,
# then one brief parenthetical reason, all on a single line
# inside the 140-character gate. The joke has to survive
# being read mid-incident, so it stays short and specific.
# v5 angle: escalation escapes the team — grandma now runs the incident.
text = "Pager Woke Grandma (she's now incident commander)"

assert 1 <= len(text) <= 140, len(text)
assert "\n" not in text
head, sep, reason = text.partition("(")
assert sep and reason.endswith(")"), text
assert len(head.strip().split()) == 3, head
assert len(reason) > 2, reason

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
