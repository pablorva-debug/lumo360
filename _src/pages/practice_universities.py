from _blocks import section, cards, checks, steps, prose, compare, pull

PAGE = {
    "slug": "lumopractice/university-careers-services",
    "brand": "practice",
    "footer_label": "For university careers services",
    "related_blurb": "Cover the whole cohort, not the hundred who book early",
    "priority": "0.8",
    "lastmod": "2026-12-08",
    "title": "Interview practice for university careers services",
    "description": ("Give every student a real practice interview and specific feedback, without "
                    "adding adviser hours. Built for university and college careers teams."),
    "og_title": "Interview practice for every student, not just the ones who book early",
    "crumb": "University careers services",
    "kicker": "Universities and colleges",
    "h1": "Your mock interviews are good.<br>There just <em>aren't enough of them.</em>",
    "sub": ("A proper mock interview and written feedback costs the best part of an adviser hour. "
            "Multiply that by a cohort and the maths stops working, so practice gets rationed — "
            "usually to the students who already interview well. This fixes the supply, not the "
            "quality."),
    "secondary": ("What students receive", "#report"),
    "related": ["lumopractice", "lumopractice/mock-interview-software"],
    "sections": [
        section(
            "maths", "The arithmetic", "Where the hours actually go",
            prose(
                "A single mock interview is rarely a single hour. There is the interview, the "
                "written feedback, the follow-up when the student wants to talk it through, and "
                "the booking admin around all of it. Run that properly and a team of four can "
                "reach a few hundred students a year.",
                "The constraint shows up in the worst possible place. Students who book early "
                "tend to be the ones already on top of their applications. The students who would "
                "gain most — first in family, international students facing an unfamiliar "
                "interview culture, anyone who has never been interviewed — are the least likely "
                "to put their hand up for an hour of being assessed by a stranger.",
                "So the question is not whether mock interviews work. It is how to give the "
                "other eighty per cent of the cohort something real.",
            ),
            cls="bg-white"),
        section(
            "compare", "The difference", "What students have now, and what this adds",
            compare("Typical provision", "With Lumo Practice", [
                ("Who gets a mock interview",
                 "The students who book, usually the confident ones",
                 "Anyone who wants one, as many times as they want"),
                ("When",
                 "Office hours, booked in advance, weeks ahead in peak season",
                 "Whenever they like, including the night before"),
                ("Roles covered",
                 "The ones your team knows well",
                 "Built from whatever role the student is applying for"),
                ("Feedback",
                 "Written up afterwards, from the adviser's notes",
                 "Quotes what the student said, with the audio to listen back"),
                ("Adviser time per student",
                 "Most of an hour, plus follow-up",
                 "None, until the student wants a human conversation"),
                ("What the adviser then does",
                 "Runs the next mock interview",
                 "Works with the students the report flags as struggling"),
            ],
            note="This is not a replacement for your advisers. It is a way of making sure they "
                 "spend their hours on the conversations that need a person in the room."),
            sub="The aim is not to replace the mock interview. It is to stop it being the "
                "only option."),
        section(
            "report", "What students receive", "A report they will actually read",
            checks([
                ("Where they stand, in plain words",
                 "A four-step readiness scale with the single change that would move them up. No "
                 "mark, no percentage, nothing that reads like an assessment."),
                ("The one thing to fix",
                 "Students do not act on a list of twenty improvements. The report names one "
                 "change and gives them a sentence they can say out loud next time."),
                ("Their strongest answer, rebuilt",
                 "The best story they told, laid out in the structure interviewers expect, with "
                 "the missing part left as a gap for them to complete themselves."),
                ("Question by question, in their own words",
                 "What was asked, which parts of the answer landed, which were only touched on, "
                 "and quotes from the transcript so none of it is arguable."),
                ("Questions to ask at the end",
                 "Specific to the role and to what they discussed, so the final two minutes of "
                 "the real interview stop being wasted."),
            ]),
            sub="Written to the student, in language a nervous first-year can follow.",
            cls="dark"),
        section(
            "rollout", "Getting started", "How this usually lands in a careers service",
            steps([
                ("Start with one cohort",
                 "A single department, a placement year group, or the students on a graduate "
                 "scheme deadline. Enough to see whether they use it, small enough to change "
                 "your mind about."),
                ("Set the roles that matter",
                 "The graduate schemes and part-time roles your students actually apply for. The "
                 "interview is built from the role, so you are not stuck with generic questions."),
                ("Point students at it, then get out of the way",
                 "It works best as something students do alone, in the evening, without booking "
                 "anything. Advisers pick up the ones who want to talk afterwards."),
            ])),
        section(
            "trust", "Privacy", "Why students will use it",
            prose(
                "A student recording themselves being bad at interviews needs to be certain it "
                "goes nowhere. The practice report is addressed to them, it is never shared with "
                "an employer or a recruitment agency, and it produces no ranking of your cohort.",
                "The link stops working after a few days by itself, and the student can switch it "
                "off or delete the whole interview without asking anyone, including you. If you "
                "need evidence of engagement for reporting purposes, that is a conversation worth "
                "having explicitly rather than something we take by default.",
            ),
            cls="bg-white"),
        pull("The students who most need interview practice are the least likely to book it. "
             "Anything that requires them to put their hand up will miss them.",
             "The case for self-serve practice"),
    ],
    "faqs": [
        ("Does this replace our mock interview programme?",
         "No, and it works badly if it is sold that way internally. It covers the students your "
         "team cannot reach, and it gives the students who do see an adviser something to have "
         "already attempted. The adviser conversation gets better because it is no longer "
         "starting from zero."),
        ("Can students see each other's results, or can we rank the cohort?",
         "No. The report belongs to the student. There is no league table and no comparison "
         "between students, by design — the moment it becomes something they are judged on, the "
         "students who need it most stop using it."),
        ("What about international students interviewing in a second language?",
         "The feedback describes how the answer was built rather than how polished the delivery "
         "was, which is usually the more useful thing to work on. Students can repeat an "
         "interview as often as they want, which matters more here than anywhere."),
        ("Will an employer ever get hold of a student's practice report?",
         "No. It is not a screening result, it is never shared with an employer or a recruitment "
         "agency, and there is no mechanism for one to request it."),
        ("How is it priced for a university?",
         "Per institution, scaled to how many students you want to cover, and agreed in a "
         "conversation rather than from a price list. A single department and a whole university "
         "are quoted differently. Tell us the cohort size you have in mind."),
        ("How long does it take to set up?",
         "The work is deciding which roles to cover and how you tell students about it. There is "
         "nothing for students to install and no booking system to integrate with."),
    ],
}
