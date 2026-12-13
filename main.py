#!/usr/bin/env python3
# AI Coworker One-Liner Sprint entry.
# Angle: a real European figure with a hyper-specific modern scene.
# Leonardo was brilliant and famously left works unfinished; an AI
# coworker does the same thing with browser tabs instead of panels.
# Draft line, to be tightened after a length and punchline check:
#   "My AI coworker is Leonardo with Wi-Fi: brilliant at 3 a.m.,
#    400 unfinished tabs, all 'almost done, just needs varnish.'"
# The varnish joke needs the reader to know Renaissance painting;
# a named painting everyone knows should land faster and cleaner.
import os

# Final line (105 characters): genius sets up Leonardo, the tabs make
# it a modern coworker, and the Mona Lisa is the punchline everyone
# gets on first reading. Brevity and freshness over explaining varnish.
LINE = ("My AI coworker is Leonardo with Wi-Fi: genius at 3 a.m., "
        "400 unfinished tabs, none of them the Mona Lisa.")


def destination():
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        return chosen
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    return "output"


def run():
    if not 1 <= len(LINE) <= 120:
        raise SystemExit(f"line length {len(LINE)} outside 1..120")
    if "\n" in LINE or "Leonardo" not in LINE:
        raise SystemExit("line must stay one line, Leonardo included")
    if "400 unfinished tabs" not in LINE:
        raise SystemExit("hyper-specific scene missing: keep the tabs")
    folder = destination()
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w",
              encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    run()
