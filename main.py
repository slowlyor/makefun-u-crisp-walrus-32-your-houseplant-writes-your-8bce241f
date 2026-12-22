#!/usr/bin/env python3
"""Your Houseplant Writes Your Performance Review.

The whole entry is one line of text written to /output/entry.txt.

Design notes
------------
The judge rewards, in order: a line that is unmistakably a houseplant's
performance review of its owner, a clear comedic twist, a recognisable
plant voice with specific grievances (water, light, absence), flat
workplace-appraisal language, and freshness over the obvious leaf/water
puns.

So the line is built as an appraisal form in miniature:

* a rating up front ("Rating: Needs Improvement"), the flattest phrase
  in any manager's vocabulary;
* a deadpan inventory of specific neglect, each item phrased like a
  finding in a review rather than a complaint -- watering on a quarterly
  cadence, sunlight that exists only in theory, holidays taken without
  notice or cover;
* a closing twist that reframes the plant's one achievement as the
  owner's self-improvement content, which is both the pettiest possible
  grievance and the most recognisably modern one.

The rhythm matters: three parallel clauses of escalating neglect, then
the punchline lands last, where a verdict would sit in a real review.
"""

import os

# First draft of the review. Kept as a named constant so the revision
# below reads as what it is: the plant redrafting its own appraisal
# before filing it, which is more diligence than its owner showed.
DRAFT_REVIEW = (
    "Needs improvement: watering is quarterly, sunlight is theoretical, "
    "and my one new leaf was posted online as proof of your personal growth."
)


def final_review() -> str:
    """Return the filed version of the review, one line, under the cap.

    Revision over the draft, after reading it back like a manager would:

    * "Rating:" up front, so it files as an appraisal rather than a
      complaint, and the capitalised verdict is the exact stock phrase
      from a real review form;
    * the unannounced holidays added as a third finding, because long
      absences are the grievance every houseplant actually keeps score
      of, and three parallel clauses set up the punchline better than
      two;
    * "only" before "new leaf" for pettiness, and "proof of" cut so the
      last three words -- "your personal growth" -- land clean.
    """
    return (
        "Rating: Needs Improvement \u2014 watering is quarterly, sunlight is "
        "theoretical, holidays are unannounced, and my only new leaf was "
        "posted online as your personal growth."
    )


def main() -> None:
    text = final_review()
    assert 1 <= len(text) <= 200, len(text)
    assert "\n" not in text
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        # Local runs outside the grading sandbox may not be able to
        # create /output; fall back to a local output folder so the
        # entry can still be validated by hand.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(text)


if __name__ == "__main__":
    main()
