#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say.

An entry for the make.fun competition
"What Your Rice Cooker Has Been Waiting to Say"
(u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143).

Running this program prints the one line the rice cooker has been
holding in for decades: it has fed three generations of the family
without a single thank-you, while the cat — who does nothing — has
a name, and the cooker itself is still just "the rice cooker". That
last clause is the real grievance: decades of service, not even a name.
"""

LINE = (
    "I have fed three generations of this family without a single "
    "thank-you, and the cat, who does nothing, has a name \u2014 I am "
    "still just 'the rice cooker'."
)


def what_it_has_been_waiting_to_say() -> str:
    """Return the rice cooker's one line."""
    return LINE


def main() -> None:
    print(what_it_has_been_waiting_to_say())


if __name__ == "__main__":
    main()
