from _blocks import section, cards, checks, steps, prose, pull

PROMISE = """    <div class="promise">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" aria-hidden="true">
        <path d="M12 2.5 4.5 5.8v5.4c0 4.6 3.2 8.9 7.5 10.3 4.3-1.4 7.5-5.7 7.5-10.3V5.8L12 2.5Z"
          stroke="#0E5244" stroke-width="1.6" stroke-linejoin="round"/>
        <path d="m8.8 11.9 2.3 2.3 4.1-4.5" stroke="#0E5244" stroke-width="1.6"
          stroke-linecap="round" stroke-linejoin="round"/>
      </svg>
      <p><strong>No employer ever sees this.</strong> A practice report is advice for the student
      and nobody else. It is never shared with an employer or a recruitment agency, the link
      expires on its own, and the student can switch it off or delete everything at any time.</p>
    </div>"""

_CHECK = ('<svg aria-hidden="true" width="10" height="10" viewBox="0 0 10 10" fill="none">'
          '<path d="M1.5 5.5L3.5 7.5L8.5 2.5" stroke="#1A8A7A" stroke-width="1.5" '
          'stroke-linecap="round" stroke-linejoin="round"/></svg>')
_LOGO = ('<svg aria-hidden="true" width="{s}" height="{s}" viewBox="0 0 44 44" fill="none">'
         '<circle cx="22" cy="22" r="16" stroke="#1A3252" stroke-width="2.5" stroke-dasharray="84 16" '
         'stroke-dashoffset="4" stroke-linecap="round"/>'
         '<circle cx="22" cy="22" r="9" stroke="#2060A8" stroke-width="2" stroke-dasharray="44 12" '
         'stroke-dashoffset="-8" stroke-linecap="round"/>'
         '<circle cx="22" cy="22" r="2.5" fill="#2060A8"/></svg>')


def _wave(heights, step):
    return "\n".join(
        f'            <div class="vw-bar" style="height:{h}px; animation-delay:{i * step:.2f}s;"></div>'
        for i, h in enumerate(heights))


# The same simulated-call graphic as the Lumo360 home page hero, with the
# right-hand panel swapped for what a student actually receives. Deliberately
# no percentages and no hiring verdict: Practice never scores or ranks anyone.
HERO_VISUAL = f"""<div class="hero-visual" aria-hidden="true">
        <div class="hero-mockup">
          <div class="mock-bar">
            <div class="mock-bar-left">
              {_LOGO.format(s=16)}
              <span class="wm">Lumo <span>Practice</span></span>
            </div>
            <div class="mock-bar-nav">
              <div class="active">Interview</div>
              <div>Report</div>
              <div>Privacy</div>
            </div>
          </div>
          <div class="mock-body">
            <div class="mock-voice">
              <div class="voice-live"><div class="voice-live-dot"></div>Practice interview</div>
              <div class="voice-candidate-name">Amira Khan</div>
              <div class="voice-candidate-role">Graduate analyst scheme</div>
              <div class="voice-waveform">
{_wave([8, 18, 32, 24, 40, 28, 16, 36, 20, 44, 14, 30, 22, 38, 12], 0.08)}
              </div>
              <div class="voice-question-label">Current question · Teamwork</div>
              <div class="voice-question">"Tell me about a time a group project was going badly. What did you do?"</div>
              <div class="voice-timer">
                <span class="voice-timer-time">11:48</span>
                <div class="voice-timer-track"><div class="voice-timer-fill"></div></div>
                <span class="voice-timer-label">Q4 / 6</span>
              </div>
              <div class="voice-transcript">
                <div class="vt-label">Live Transcript</div>
                <div class="vt-line"><strong>Amira:</strong> "...I set up a call so everyone knew who was doing what, and we sorted it out in the end."</div>
              </div>
            </div>
            <div class="mock-eval">
              <div class="eval-title">Your practice report</div>
              <div class="eval-candidate">
                <div class="eval-avatar">AK</div>
                <div>
                  <div class="eval-cand-name">Amira Khan</div>
                  <div class="eval-cand-role">Graduate analyst · 20 min interview</div>
                </div>
              </div>
              <div class="eval-label">Where you are</div>
              <div class="ready-scale"><span class="on"></span><span class="on"></span><span></span><span></span></div>
              <div class="ready-names"><span>Early days</span><span class="here">Getting there</span><span>Almost ready</span><span>Interview-ready</span></div>
              <div class="eval-label">The one thing to change</div>
              <div class="eval-change">
                <p>You said what you did, but never how it ended. Finish with the result.</p>
                <p>Try: "...and we handed it in two days early."</p>
              </div>
              <div class="eval-verdict">
                <div class="eval-verdict-label">Quoted from your answer</div>
                <div class="eval-verdict-text">"...we sorted it out in the end"</div>
              </div>
              <div class="evidence-tag">{_CHECK} Only you can see this</div>
            </div>
          </div>
        </div><!-- end hero-mockup (desktop) -->

        <div class="hero-mockup-mobile">
          <div class="mmob-bar">
            <div class="mmob-bar-left">
              {_LOGO.format(s=18)}
              <span class="wm">Lumo <span>Practice</span></span>
            </div>
            <div class="mmob-live"><div class="mmob-live-dot"></div>Practice interview</div>
          </div>
          <div class="mmob-candidate">
            <div class="mmob-avatar">AK</div>
            <div>
              <div class="mmob-cand-name">Amira Khan</div>
              <div class="mmob-cand-role">Graduate analyst scheme · Q4 of 6</div>
            </div>
          </div>
          <div class="mmob-wave">
{_wave([8, 20, 34, 24, 42, 28, 16, 38, 22, 44, 14, 30, 18, 36, 10, 26, 40, 20], 0.08)}
          </div>
          <div class="mmob-scores">
            <div class="mmob-scores-label">Your practice report</div>
            <div class="ready-scale"><span class="on"></span><span class="on"></span><span></span><span></span></div>
            <div class="ready-names"><span>Early days</span><span class="here">Getting there</span><span>Almost ready</span><span>Interview-ready</span></div>
            <div class="eval-change">
              <p>You said what you did, but never how it ended. Finish with the result.</p>
            </div>
          </div>
          <div class="mmob-verdict">
            <div>
              <div class="mmob-verdict-tag">The one thing to change</div>
              <div class="mmob-verdict-text">Say how it ended</div>
            </div>
            <div class="mmob-verdict-badge">{_CHECK} Only you</div>
          </div>
        </div><!-- end hero-mockup-mobile -->
      </div><!-- end hero-visual -->"""

PAGE = {
    "slug": "lumopractice",
    "hero_visual": HERO_VISUAL,
    "brand": "practice",
    "footer_label": "Lumo Practice",
    "related_blurb": "Interview practice with feedback specific enough to act on",
    "priority": "0.9",
    "lastmod": "2026-12-09",
    "title": "Lumo Practice | Interview practice that says what to fix",
    "description": ("Every student gets a real practice interview and a report that names what to "
                    "change. Built for careers services, employability programmes and jobcentres."),
    "og_title": "Give every student the interview practice only a few of them get",
    "kicker": "For careers services and employability teams",
    "h1": "Everyone says <em>practise.</em><br>Almost nobody can say what to fix.",
    "sub": ("Your students can read about interviews all day. What changes an outcome is someone "
            "sitting through one with them and saying exactly which answer fell apart and why. "
            "Lumo Practice does that part, for every student, in about twenty minutes."),
    "secondary": ("See what a student gets", "#report"),
    "related": ["lumopractice/university-careers-services", "lumopractice/mock-interview-software"],
    "sections": [
        section(
            "problem", "The gap", "Mock interviews work. That has never been the problem.",
            cards(
                ("THE CONSTRAINT", "There are more students than hours",
                 ["A proper mock interview plus written feedback is the best part of an hour of "
                  "adviser time, and that is before the follow-up.",
                  "The students who book one tend to be the confident ones who need it least.",
                  "Peak demand lands in the same six weeks as everything else in the calendar.",
                  "Students apply for roles nobody on the team has interviewed for."]),
                ("WHAT CHANGES", "Practice stops being rationed",
                 ["Every student can have one, in the evening, the night before, as many times as "
                  "they want.",
                  "Each one is set for the actual role they are applying for.",
                  "Feedback quotes what they said, so it is impossible to argue with.",
                  "Advisers spend their hours on the students who need a human."], True)),
            sub="It is rationed, and the rationing falls in the wrong place.",
            cls="bg-white"),
        section(
            "how", "How it works", "Three steps, no setup for the student",
            steps([
                ("You set it for a role — or the student does",
                 "Paste in a job description, or let the student upload the role they are "
                 "actually applying for. The interview is built around the competencies that "
                 "role is assessed on, so a retail assistant and a graduate analyst are not "
                 "asked the same four questions."),
                ("The student has a real conversation",
                 "They talk. The interviewer listens and follows up on what they actually said, "
                 "the way a person would. It takes around twenty minutes and happens whenever "
                 "suits them."),
                ("They get a report they can act on",
                 "Where they are now, the single thing to change, their best answer rebuilt with "
                 "the missing piece marked, and a breakdown of every question with their own "
                 "words quoted back."),
            ])),
        section(
            "report", "What the student gets", "Feedback specific enough to be useful",
            checks([
                ("A straight answer on where they are",
                 "Early days, getting there, almost ready, or interview-ready — with the one "
                 "thing standing between them and the next step."),
                ("One change, not twenty",
                 "A list of twenty improvements is a list nobody acts on. The report leads with "
                 "a single change and a sentence they can literally say next time."),
                ("Their best story, rebuilt",
                 "The strongest answer they gave, laid out in the shape interviewers expect, with "
                 "the part they left out marked as a gap for them to fill in."),
                ("Every question, in their own words",
                 "What was asked, how it went, which parts of the answer landed and which were "
                 "only touched on — quoted from what they said, with the audio to listen back."),
                ("Questions to ask at the end",
                 "Drawn from the role and from what they talked about, so the last two minutes "
                 "of their real interview stop being a blank."),
            ]),
            sub="Not a score out of ten. A description of what happened and what to do about it.",
            cls="dark"),
        section(
            "who", "Who it is for", "Three kinds of organisation, one problem",
            cards(
                ("UNIVERSITIES AND COLLEGES", "Careers and employability services",
                 ["Cover the whole cohort, not the hundred who book early.",
                  "Set it for graduate schemes, placements and part-time work alike.",
                  "Free adviser time for the conversations that need a person."]),
                ("TRAINING AND EMPLOYABILITY", "Programmes and providers",
                 ["Give participants repeated practice between sessions.",
                  "Evidence of practice completed, without marking it yourself.",
                  "Works for entry-level and first-job roles, not just graduate ones."]),
                ("PUBLIC EMPLOYMENT", "Jobcentres and work coaches",
                 ["Practice for people who have not interviewed in years.",
                  "Fits in a twenty-minute slot, or at home afterwards.",
                  "Plain feedback with no jargon and no score to feel judged by."])),
            sub="Different buyers, same shortage of hours."),
    ],
    "faqs": [
        ("Does an employer or recruiter ever see a student's practice report?",
         "No. A practice report is advice for the student. It is never shared with an employer or "
         "a recruitment agency, it is not a screening result, and there is no mechanism for "
         "anyone to request it. The student controls the link and can delete the whole interview."),
        ("How long does a practice interview take?",
         "Around twenty minutes of conversation, plus the time the student spends reading the "
         "report afterwards. There is nothing to install and no slot to book with a person."),
        ("Is this the same thing as Lumo360?",
         "It is the same interview engine, pointed at a completely different job. Lumo360 helps "
         "employers screen candidates. Lumo Practice helps people get better at being "
         "interviewed. Nothing passes between them."),
        ("Can it cover the roles our students actually apply for?",
         "The interview is built from the role you set it for, rather than from a fixed question "
         "bank, so it covers part-time and entry-level work as well as graduate schemes."),
        ("Does it give students a score or a pass mark?",
         "No. It places them on a four-step readiness scale and explains what would move them up. "
         "The point is to describe what happened in the interview, not to grade the person."),
        ("How much does it cost?",
         "Pricing is agreed with each institution and scales with the number of students you want "
         "to cover, so a single department and a whole university are not quoted the same way. "
         "Tell us roughly how many students you have in mind and we will come back with a number."),
        ("Can a student delete their interview?",
         "Yes, at any time, and they do not have to ask anyone. The link expires on its own after "
         "a few days, and there is a button on the report to switch the link off or delete "
         "everything, confirmed by email."),
    ],
}
