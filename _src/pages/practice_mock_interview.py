from _blocks import section, cards, checks, steps, prose, qa, pull

PAGE = {
    "slug": "lumopractice/mock-interview-software",
    "brand": "practice",
    "footer_label": "Mock interview software",
    "related_blurb": "What to look for, and what most practice tools get wrong",
    "priority": "0.8",
    "lastmod": "2026-12-08",
    "title": "Mock interview software: what to look for",
    "description": ("Most mock interview tools record an answer and hand back a score. A guide to "
                    "what actually helps someone improve, and the questions to ask any provider."),
    "og_title": "Mock interview software: what actually helps someone improve",
    "crumb": "Mock interview software",
    "kicker": "Buyer's guide",
    "h1": "Most mock interview tools <em>record.</em><br>Very few of them teach.",
    "sub": ("There is a lot of practice software that will film someone answering a question and "
            "hand back a confidence score. Almost none of it tells the person which sentence let "
            "them down. This is what separates the two, and the questions worth asking any "
            "provider before you buy."),
    "secondary": ("Jump to the questions", "#questions"),
    "related": ["lumopractice", "lumopractice/university-careers-services"],
    "sections": [
        section(
            "problem", "The common failure", "A score is not feedback",
            prose(
                "The standard shape of a practice tool is this: a question appears on screen, the "
                "person records an answer into their webcam, and a few seconds later they get "
                "numbers — eye contact, filler words, pace, sometimes an overall rating out of "
                "a hundred.",
                "None of that tells them what to do differently. A person told they said \"um\" "
                "eleven times will try to say \"um\" less, which is not the thing that cost them "
                "the job. The thing that cost them the job was usually that they described a "
                "situation at length and never said what happened in the end.",
                "Useful feedback has to be about the content of the answer, which means something "
                "has to actually understand what was said.",
            ),
            cls="bg-white"),
        section(
            "tests", "What to look for", "Five things that separate practice from recording",
            checks([
                ("It is a conversation, not a form",
                 "If the next question is the same whatever the person just said, it is a "
                 "recording booth. Real interviewers follow up, and following up is where "
                 "candidates come unstuck."),
                ("Feedback quotes what they said",
                 "Generic advice bounces off. The person needs to see their own sentence and "
                 "read why it did not land. Anything less and they will assume it does not "
                 "apply to them."),
                ("It names one change, not twenty",
                 "A long list of improvements is a list nobody acts on. The useful output is the "
                 "single thing that would most change the next interview."),
                ("It is built from the role",
                 "A warehouse role and a graduate analyst role are assessed on different things. "
                 "A fixed question bank cannot cover both, and the person notices immediately "
                 "when the questions do not fit."),
                ("The results go nowhere",
                 "Anyone asked to record themselves failing needs to know it cannot reach an "
                 "employer. If a tool cannot say that plainly, the people who most need practice "
                 "will not use it."),
            ]),
            sub="Hold any tool to these, including this one.",
            cls="dark"),
        section(
            "questions", "Before you buy", "Questions worth putting to any provider",
            qa([
                ("ASK", "Can you show me a real report, not a screenshot?",
                 ["A slide showing a dashboard tells you nothing. Ask to see an entire report "
                  "produced from an actual interview, the way the person receiving it sees it.",
                  "Read it as if you were a nervous nineteen-year-old. If you cannot tell what "
                  "you are supposed to do next, neither can they."],
                 "We will send you a complete sample report before you commit to anything."),
                ("ASK", "Does the feedback quote the person, or describe them?",
                 ["\"Your answer lacked structure\" is a description. \"You said this, and never "
                  "said what happened afterwards\" is feedback.",
                  "Ask specifically whether the report contains the person's own words."],
                 "Every section of our report quotes the transcript, with the audio alongside it."),
                ("ASK", "What happens if someone applies for a role you have never seen?",
                 ["Question banks run out. Ask what the tool does with an unusual role, a "
                  "part-time job, or a sector the provider has not built content for."],
                 "The interview is generated from the role you set, not selected from a library."),
                ("ASK", "Who else can see the results?",
                 ["Ask directly whether results can be exported to an employer, shared with an "
                  "institution, or used to rank a cohort — and whether the person can delete "
                  "their own data without asking permission."],
                 "Nobody. Never shared with employers or agencies, no ranking, and the person can "
                 "delete everything themselves."),
                ("ASK", "Is this a screening product with a different label on it?",
                 ["Several practice tools are hiring tools repackaged. That matters, because the "
                  "incentives point the wrong way and the feedback is written to justify a "
                  "decision rather than to teach."],
                 "Lumo Practice shares an engine with our hiring product and nothing else. No "
                 "data moves between them and a practice interview produces no hiring decision."),
            ]),
            sub="If a provider cannot answer these in a first call, that is itself an answer."),
        section(
            "approach", "How Lumo Practice works", "Twenty minutes, then something to act on",
            steps([
                ("An interview built from the role",
                 "You set the job. The questions come from what that role is genuinely assessed "
                 "on, so the person is not answering graduate-scheme questions about a shift in "
                 "a shop."),
                ("A conversation that follows up",
                 "The interviewer listens and probes what was actually said, the way a person "
                 "would, rather than reading the next item on a list."),
                ("A report that points at sentences",
                 "Where they stand, the one thing to change, their best answer rebuilt with the "
                 "gap marked, and every question broken down with their own words quoted back."),
            ])),
        pull("Nobody ever improved at interviews by being told they blinked too much. "
             "They improve when someone shows them the sentence that fell apart.",
             "The short version"),
    ],
    "faqs": [
        ("What is mock interview software?",
         "Any tool that lets someone rehearse a job interview and get feedback without taking up "
         "another person's time. The useful ones hold a conversation and explain what to change; "
         "the weaker ones record an answer and return a score."),
        ("Is AI feedback as good as a careers adviser?",
         "No, and anyone claiming otherwise is overselling. An adviser who knows the student and "
         "the sector will always be better. The argument for software is availability: most "
         "people get no practice at all, and the realistic comparison is with nothing."),
        ("Do these tools judge how someone looks or sounds?",
         "Many do, scoring eye contact, expression and filler words. We deliberately do not. "
         "Those measures are weakly related to doing the job well and they penalise people for "
         "accent, disability and nerves. The feedback is about the substance of the answer."),
        ("Can someone practise more than once?",
         "Yes, and they should. The second attempt at a question they fluffed is where most of "
         "the improvement happens."),
        ("Is the person's practice data used to train anything, or shared?",
         "A practice report is never shared with an employer or a recruitment agency and produces "
         "no hiring decision. The link expires on its own and the person can delete the whole "
         "interview themselves at any time."),
        ("How is Lumo Practice priced?",
         "It is sold to institutions rather than to individuals, and priced per organisation "
         "against the number of people you want to cover. We agree it in a conversation rather "
         "than from a price list."),
    ],
}
