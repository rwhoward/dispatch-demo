"""Section 30: ten slides of corporate jargon that say nothing at all.

A joke in the middle of the demo. The text is fixed here, so every build
gives the same slides.
"""

SLIDES = [
    (
        "Unlocking Holistic Synergy",
        [
            "Synergy is the synergy that synergizes our synergies",
            "We align cross-functional alignment across all functions",
            "Every stakeholder is a holder of stakes, holistically",
            "Value is created when value is created at scale",
        ],
    ),
    (
        "The Paradigm Shift Paradigm",
        [
            "Shifting paradigms requires a paradigm for shifting",
            "Yesterday's paradigm is tomorrow's legacy mindset",
            "We think outside the box, then build a bigger box",
            "The shift is already happening, or about to, or both",
        ],
    ),
    (
        "Leveraging Core Competencies",
        [
            "We leverage our leverage to maximize leverageability",
            "Our core competencies are competent at their core",
            "Strategic optionality unlocks optional strategies",
        ],
    ),
    (
        "Moving the Needle, Holistically",
        [
            "We move the needle by repositioning the haystack",
            "Every needle-moving initiative is an initiative",
            "Impact is impactful when it lands with impact",
            "Bandwidth permitting, the needle will be moved",
        ],
    ),
    (
        "Our North Star Vision",
        [
            "Our north star points toward the north star",
            "We navigate by vision, mission and visionary missions",
            "The roadmap is a journey, and the journey is a roadmap",
            "Directionally, we are heading in a direction",
        ],
    ),
    (
        "Harvesting Low-Hanging Fruit",
        [
            "First, we pick the low-hanging fruit",
            "Then we reframe the higher fruit as lower fruit",
            "Fruit-forward thinking drives orchard-level outcomes",
            "No fruit is too low to be strategically harvested",
        ],
    ),
    (
        "Let's Circle Back on That",
        [
            "We circle back to close the loop on circling back",
            "Let's take this offline and bring it back online",
            "Action items will be actioned in an actionable way",
            "Per my last message, see my next message",
        ],
    ),
    (
        "Best-in-Class Thought Leadership",
        [
            "Thought leaders lead thoughts toward thoughtful leadership",
            "We ideate on ideation to drive idea-driven ideas",
            "Our learnings are learned and our asks are asked",
            "Going forward, we will proceed in a forward direction",
        ],
    ),
    (
        "Scalable Value-Add Ecosystems",
        [
            "Our ecosystem is a system of systems, ecologically",
            "We add value by adding value to the value add",
            "Scale is achieved when things become scalable",
            "Best practices are the practices that are best",
            "Every touchpoint is a point we can touch",
        ],
    ),
    (
        "Key Takeaways",
        [
            "Synergy, paradigms and leverage remain key",
            "Core competencies stay core and competent",
            "The north star still points north",
            "We will circle back to move the needle on the fruit",
        ],
    ),
]


def build(prs, theme):
    for title, bullets in SLIDES:
        theme.add_content_slide(prs, title, bullets)
