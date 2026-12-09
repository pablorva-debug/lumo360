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


# Icons and small previews for the three "How it works" cards (see steps(visuals=...)).
_ICON_ROLE = ('<svg viewBox="0 0 24 24"><path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4"/>'
              '<path d="M9 12h6M9 15.5h6M9 8.5h2"/></svg>')
_ICON_TALK = ('<svg viewBox="0 0 24 24"><rect x="9" y="3" width="6" height="11" rx="3"/>'
              '<path d="M6 11a6 6 0 0 0 12 0M12 17v4M9 21h6"/></svg>')
_ICON_REPORT = ('<svg viewBox="0 0 24 24"><rect x="3.5" y="15" width="3.5" height="5.5" rx="1"/>'
                '<rect x="8.5" y="11" width="3.5" height="9.5" rx="1"/>'
                '<rect x="13.5" y="7" width="3.5" height="13.5" rx="1"/>'
                '<rect x="18.5" y="3" width="3.5" height="17.5" rx="1"/></svg>')
_TICK = ('<svg viewBox="0 0 10 10"><path d="M1.5 5.5L3.5 7.5L8.5 2.5"/></svg>')

STEP_VISUALS = [
    (_ICON_ROLE,
     '<span class="sk w90"></span><span class="sk w75"></span><span class="sk w55"></span>'
     f'<span class="step-chip">{_TICK} Graduate analyst</span>'),
    (_ICON_TALK,
     '<div class="mini-wave">\n'
     + _wave([10, 20, 32, 22, 36, 26, 14, 34, 18, 38, 12, 28, 20, 32, 16, 24, 36, 14], 0.08)
     + '\n</div><div class="mini-meta"><span>Question 4 of 6</span><span>11:48</span></div>'),
    (_ICON_REPORT,
     '<div class="ready-scale"><span class="on"></span><span class="on"></span><span></span><span></span></div>'
     '<div class="ready-names"><span>Early days</span><span class="here">Getting there</span>'
     '<span>Almost ready</span><span>Interview-ready</span></div>'
     '<div class="mini-change"><strong>One thing to change:</strong> say how it ended</div>'),
]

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
    "sub": ("Students can read about interviews all day. What helps is someone saying which "
            "answer fell apart, and why. Lumo Practice does that for every student, in about "
            "twenty minutes."),
    "secondary": ("See what a student gets", "#report"),
    "related": ["lumopractice/university-careers-services", "lumopractice/mock-interview-software"],
    "sections": [
        section(
            "problem", "The gap", "Mock interviews work. That has never been the problem.",
            cards(
                ("THE CONSTRAINT", "There are more students than hours",
                 ["A proper mock interview takes most of an adviser hour.",
                  "The students who book are usually the ones who need it least.",
                  "Demand peaks in the same six weeks as everything else."]),
                ("WHAT CHANGES", "Practice stops being rationed",
                 ["Every student gets one, any time, as often as they like.",
                  "Each is set for the role they are actually applying for.",
                  "Advisers keep their hours for the students who need a person."], True)),
            cls="bg-white"),
        section(
            "how", "How it works", "Three steps, no setup for the student",
            steps([
                ("Set the role",
                 "Paste in a job description, or let the student upload their own. The "
                 "questions are built around that role."),
                ("The student has a conversation",
                 "About twenty minutes, whenever suits them. The interviewer follows up on what "
                 "they actually said."),
                ("They get a report",
                 "Where they stand, the one thing to change, and their own words quoted back."),
            ], visuals=STEP_VISUALS)),
        section(
            "report", "What the student gets", "Feedback specific enough to be useful",
            checks([
                ("Where they stand",
                 "Early days to interview-ready, in plain words."),
                ("One change, not twenty",
                 "A single fix, and a sentence they can say next time."),
                ("Their best answer, rebuilt",
                 "Their strongest story, with the missing piece marked."),
                ("Every question, quoted",
                 "Their own words, with the audio to listen back."),
            ]),
            sub="Not a score out of ten. It also suggests questions to ask at the end.",
            cls="dark"),
        section(
            "who", "Who it is for", "Three kinds of organisation, one problem",
            cards(
                ("UNIVERSITIES AND COLLEGES", "Careers and employability services",
                 ["Cover the whole cohort, not just the early bookers.",
                  "Graduate schemes, placements and part-time work alike."], True),
                ("TRAINING AND EMPLOYABILITY", "Programmes and providers",
                 ["Repeated practice between sessions.",
                  "Evidence of practice, without marking it yourself."], True),
                ("PUBLIC EMPLOYMENT", "Jobcentres and work coaches",
                 ["Practice for people who have not interviewed in years.",
                  "Plain feedback, with no score to feel judged by."], True),
                cols=3)),
    ],
    "faqs": [
        ("Does an employer or recruiter ever see a student's practice report?",
         "No. A practice report is advice for the student only. It is never shared with an "
         "employer or a recruitment agency. The link expires on its own, and the student can "
         "switch it off or delete the whole interview at any time."),
        ("How long does a practice interview take?",
         "About twenty minutes of conversation, plus reading the report. There is nothing to "
         "install and no slot to book."),
        ("Is this the same thing as Lumo360?",
         "It is the same interview engine pointed at a different job. Lumo360 helps employers "
         "screen candidates. Lumo Practice helps people get better at being interviewed. "
         "Nothing passes between them."),
        ("Can it cover the roles our students actually apply for?",
         "Yes. The interview is built from the role you set, not a fixed question bank, so "
         "part-time and entry-level work are covered as well as graduate schemes."),
        ("Does it give students a score or a pass mark?",
         "No. It places them on a four-step readiness scale and explains what would move them "
         "up. It describes the interview; it does not grade the person."),
        ("How much does it cost?",
         "Pricing is agreed per institution and scales with the number of students. Tell us "
         "roughly how many and we will come back with a number."),
    ],
}
