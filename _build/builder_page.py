import html
e = html.escape

TOOL_TYPES = [
    ("Slider simulator", "cause and effect, changing variables"),
    ("Drag and drop sorter", "sorting, sequencing, matching"),
    ("Labelled diagram explorer", "parts of a system or structure"),
    ("Interactive timeline", "chronology, change over time"),
    ("Practice quiz with hints", "retrieval practice, exam questions"),
    ("Scenario with choices", "decisions, ethics, consequences"),
    ("Interactive graph", "data, patterns, relationships"),
    ("Text explorer", "language analysis, vocabulary"),
    ("Flashcards or memory game", "key terms, languages"),
    ("Classroom utility", "name picker, timer, routines"),
]
CONTROLS = ["sliders", "buttons", "drag and drop cards", "dropdown menus", "a text box to type answers",
            "clicking on parts of a diagram", "a predict box before they test"]
FEEDBACK = [
    "explains why the answer is right or wrong, not only which it is",
    "gives a hint first and shows the answer only on the second try",
    "names the misconception if a student falls into it",
    "points students back to the part of the tool worth looking at again",
    "encourages them, with no timers or leaderboards",
]
CHECKS = [
    "three multiple-choice questions on what they explored",
    "a predict, test and explain step",
    "a reflection box with the sentence starter \"I noticed that...\"",
    "an exam-style question with a mark scheme they can reveal",
]
BOARDS = ["AQA", "Pearson Edexcel", "OCR", "WJEC Eduqas", "CCEA", "Cambridge", "IB"]
SUPPORT = [
    ("readaloud", "Add a read aloud button that reads the on-screen text"),
    ("dyslexia", "Use a dyslexia-friendly font, a cream background and short lines of text"),
    ("keywords", "Add a key words box with simple definitions"),
    ("levels", "Offer two levels, Core and Challenge, that students can switch between"),
    ("contrast", "Use high-contrast colours and never rely on colour alone to show right or wrong"),
    ("worked", "Include a worked example students can open before they start"),
]
SUPPORT_SHORT = {"readaloud": "Read aloud button", "dyslexia": "Dyslexia-friendly", "keywords": "Key words box",
                 "levels": "Core and Challenge levels", "contrast": "High contrast", "worked": "Worked example"}
DEVICES = ["Chromebooks", "iPads or tablets", "the classroom display", "phones"]
SUBJECTS = ["Art", "Biology", "Business", "Chemistry", "Computing", "Design and Technology", "Drama", "English",
            "English Literature", "French", "Geography", "History", "Maths", "Music", "Panjabi", "PE", "Physics",
            "PSHE", "Religious Studies", "Science", "Sociology", "Psychology", "Spanish"]
TEACHER_IDEAS = [
    "rewrite the passage in three versions: simplified, at the original level, and more challenging",
    "turn a list of key terms into a matching activity",
    "write five exit ticket questions that get harder as they go",
    "give feedback on a student answer against my criteria, as what went well and one next step",
    "build a retrieval quiz mixing this topic with last term's topics",
]


def opts(items, placeholder="Choose..."):
    return f'<option value="">{placeholder}</option>' + "".join(f'<option>{e(i)}</option>' for i in items)


def chips(name, items):
    return '<div class="chips">' + "".join(
        f'<label class="chip"><input type="checkbox" name="{name}" value="{e(v)}"><span>{e(l)}</span></label>'
        for v, l in items) + '</div>'


def field(id_, label, control, hint=""):
    h = f'<span class="hint">{e(hint)}</span>' if hint else ""
    return f'<div class="field"><label for="{id_}">{label}{h}</label>{control}</div>'


def text(id_, ph=""):
    return f'<input type="text" id="{id_}" placeholder="{e(ph)}" autocomplete="off">'


def area(id_, ph=""):
    return f'<textarea id="{id_}" placeholder="{e(ph)}"></textarea>'


def builder():
    years = ["Reception", *[f"Year {i}" for i in range(1, 14)], "Adult learners"]
    tool_opts = '<option value="">Choose a tool type...</option>' + "".join(
        f'<option value="{e(t)}">{e(t)} ({e(d)})</option>' for t, d in TOOL_TYPES) + '<option value="__other">Something else</option>'
    subj = '<datalist id="subjects">' + "".join(f'<option value="{s}">' for s in SUBJECTS) + '</datalist>'

    student_form = f"""
      <form class="form-card" id="student-form" onsubmit="return false">
        <h2>Describe your tool</h2>
        <p>Fill in as much as you can. Anything you leave blank is left out of the prompt.</p>
        <div class="field"><span class="label">Start from an example</span><div class="examples">
          <button type="button" class="btn btn-outline" data-example="maths">Maths</button>
          <button type="button" class="btn btn-outline" data-example="history">History</button>
          <button type="button" class="btn btn-outline" data-example="geography">Geography</button>
          <button type="button" class="btn btn-outline" data-example="science">Science</button>
        </div></div>

        <fieldset><legend><span class="n">1</span>The tool</legend>
          {field('toolType', 'Tool type', f'<select id="toolType">{tool_opts}</select>')}
          <div class="field" id="toolTypeOtherWrap" hidden><label for="toolTypeOther">Describe the tool type</label>{text('toolTypeOther', 'e.g. virtual microscope')}</div>
          {field('toolName', 'Tool name', text('toolName', 'e.g. Photosynthesis Explorer'), 'A short, catchy title students will see')}
        </fieldset>

        <fieldset><legend><span class="n">2</span>Who it's for</legend>
          <div class="row-2">
            {field('yearGroup', 'Year group', f'<select id="yearGroup">{opts(years)}</select>')}
            {field('age', 'Reading age', text('age', 'e.g. 12'), 'Filled in for you. Lower it for weaker readers.')}
          </div>
          <div class="row-2">
            {field('subject', 'Subject', '<input type="text" id="subject" list="subjects" placeholder="e.g. Biology" autocomplete="off">' + subj)}
            {field('topic', 'Topic', text('topic', 'e.g. photosynthesis'))}
          </div>
        </fieldset>

        <fieldset><legend><span class="n">3</span>The learning</legend>
          {field('keyIdea', 'The key idea students should understand', area('keyIdea', 'e.g. plants need the right amount of light, water and carbon dioxide to grow well'))}
          {field('misconception', 'A common mistake students make', area('misconception', 'e.g. thinking more of everything is always better'), 'Optional, but it helps Gemini build better feedback')}
        </fieldset>

        <fieldset><legend><span class="n">4</span>What happens on screen</legend>
          {field('doText', 'What students do', area('doText', 'e.g. change the amount of sunlight, water and CO2'))}
          <div class="field"><span class="label">Using</span>{chips('controls', [(c, c) for c in CONTROLS])}</div>
          {field('seeText', 'What students see', area('seeText', 'e.g. an animated plant that grows taller and greener near the best levels, and wilts when levels are too low or too high'))}
          {field('explainText', 'Live explanation', text('explainText', 'e.g. a short sentence underneath explaining what is happening and why'), 'Optional')}
        </fieldset>

        <fieldset><legend><span class="n">5</span>Feedback and checking</legend>
          {field('feedbackStyle', 'Feedback that...', f'<select id="feedbackStyle">{opts(FEEDBACK, "No feedback needed")}</select>')}
          {field('learningCheck', 'Finish with...', f'<select id="learningCheck">{opts(CHECKS, "Nothing extra, the tool is the activity")}</select>')}
        </fieldset>

        <fieldset><legend><span class="n">6</span>Design and support</legend>
          {field('examBoard', 'Exam board terms', f'<select id="examBoard">{opts(BOARDS, "Not needed")}</select>')}
          <div class="field"><span class="label">Support options</span>{chips('support', [(v, SUPPORT_SHORT[v]) for v, _ in SUPPORT])}</div>
          <div class="field"><span class="label">Works on</span>{chips('device', [(d, d) for d in DEVICES])}</div>
        </fieldset>
        <button type="button" class="btn btn-outline" id="student-clear">Clear the form</button>
      </form>"""

    teacher_form = f"""
      <form class="form-card" id="teacher-form" onsubmit="return false">
        <h2>Describe your teacher tool</h2>
        <p>Tools you use yourself to save planning time. They take something you paste in and give something back.</p>
        <fieldset><legend><span class="n">1</span>The tool</legend>
          {field('tName', 'Tool name', text('tName', 'e.g. Reading Level Adapter'))}
          {field('tWho', 'Who uses it', f'<select id="tWho">{opts(["teachers", "teachers in my department", "teaching assistants", "me"], "Choose...")}</select>')}
        </fieldset>
        <fieldset><legend><span class="n">2</span>What goes in</legend>
          {field('tInput', 'It should have...', text('tInput', 'e.g. a text box where I can paste in a passage of writing'))}
          {field('tButton', 'Button label', text('tButton', 'e.g. Adapt this text'))}
        </fieldset>
        <fieldset><legend><span class="n">3</span>What comes out</legend>
          {field('tIdea', 'Pick an idea, or write your own below', f'<select id="tIdea">{opts(TEACHER_IDEAS, "Choose an idea...")}</select>')}
          {field('tDoes', 'When I press the button, it should...', area('tDoes', 'e.g. rewrite the passage into three versions'))}
          {field('tLayout', 'Show the results as', f'<select id="tLayout">{opts(["three columns side by side", "a numbered list", "cards", "a printable sheet"], "Choose...")}</select>')}
          {field('tExtra', 'For each result, also...', text('tExtra', 'e.g. generate two short comprehension questions'), 'Optional')}
          <div class="field"><span class="label">Add buttons to</span>{chips('tFinish', [(x, x) for x in ["copy everything", "print", "start again"]])}</div>
        </fieldset>
        <button type="button" class="btn btn-outline" id="teacher-clear">Clear the form</button>
      </form>"""

    output = """
      <aside class="output-card" aria-live="polite">
        <h2>Your prompt</h2>
        <p class="sub">Builds as you type. Yellow parts still need filling in.</p>
        <div class="output-text" id="output"></div>
        <div class="output-actions">
          <button class="btn btn-light" id="copy-output" type="button">Copy prompt</button>
          <a class="btn btn-ghost" href="https://gemini.google.com" target="_blank" rel="noopener">Open Gemini</a>
        </div>
        <p class="meter" id="meter"></p>
        <p class="meter">In Gemini, choose Canvas from the tools menu before you paste.</p>
      </aside>"""

    followups = [
        "Make all the text and buttons bigger so it's readable on the classroom display.",
        "The [SLIDER OR BUTTON] doesn't update the [DIAGRAM OR CHART]. Fix it so it changes straight away.",
        "Add a reset button that puts everything back to the start.",
        "Add a harder level for students who finish early.",
        "Rewrite the instructions in shorter sentences for students with a lower reading age.",
        "Change the colours to [SCHOOL COLOURS] and add a title bar with the tool name.",
        "Check it works on a phone held upright and on a tablet, and fix anything that overlaps.",
        "Add a teacher notes button that explains how to use this in a lesson.",
    ]
    import re
    def bl(t):
        return re.sub(r"\[([^\]]+)\]", r'<span class="blank">[\1]</span>', e(t))
    fu = "".join(f"""
        <div class="prompt"><div class="prompt-label"><span>Follow-up {i}</span><button class="copy-btn" data-copy="fu{i}">Copy</button></div><p class="prompt-text" id="fu{i}">{bl(t)}</p></div>"""
                 for i, t in enumerate(followups, 1))

    tool_table = "".join(f'<div class="card"><h3>{e(t)}</h3><p>Good for {e(d)}.</p></div>' for t, d in TOOL_TYPES)

    return f"""
<section class="hero small">
  <div class="container">
    <span class="eyebrow">Prompt Builder</span>
    <h1>Build your own interactive tool</h1>
    <p class="lead">Pick from the lists and fill in a few blanks. You'll get a ready-made prompt to paste into Gemini Canvas, which builds the tool for you.</p>
  </div>
</section>
<div class="container">
  <div class="tabs-bar">
    <div class="tablist" role="tablist" aria-label="Who the tool is for">
      <button class="tab" role="tab" id="tab-student" aria-controls="panel-student" data-hash="student" aria-selected="true">A tool for students</button>
      <button class="tab" role="tab" id="tab-teacher" aria-controls="panel-teacher" data-hash="teacher" aria-selected="false" tabindex="-1">A tool for me</button>
      <button class="tab" role="tab" id="tab-improve" aria-controls="panel-improve" data-hash="improve" aria-selected="false" tabindex="-1">Improve it</button>
    </div>
  </div>
  <section class="tabpanel" role="tabpanel" id="panel-student" aria-labelledby="tab-student" tabindex="0">
    <div class="builder">{student_form}{output.replace('id="output"', 'id="output-student"').replace('id="copy-output"', 'id="copy-student"').replace('id="meter"', 'id="meter-student"')}
    </div>
    <div class="section-head" style="margin-top:48px"><h2>Not sure which tool type?</h2><p>Here's what each one does best.</p></div>
    <div class="grid grid-3">{tool_table}</div>
  </section>
  <section class="tabpanel" role="tabpanel" id="panel-teacher" aria-labelledby="tab-teacher" tabindex="0" hidden>
    <div class="builder">{teacher_form}{output.replace('id="output"', 'id="output-teacher"').replace('id="copy-output"', 'id="copy-teacher"').replace('id="meter"', 'id="meter-teacher"')}
    </div>
  </section>
  <section class="tabpanel" role="tabpanel" id="panel-improve" aria-labelledby="tab-improve" tabindex="0" hidden>
    <div class="intro-card c-blue"><p>Canvas rarely gets everything right first time, and that's normal. Try your tool the way a student would, then ask for one change at a time and test again after each one.</p><p>If a change breaks something, ask Gemini to undo the last change rather than starting again.</p></div>
    {fu}
  </section>
</div>
<script>window.SUPPORT_TEXT = {{{", ".join(f'"{v}": "{t}"' for v, t in SUPPORT)}}};</script>
<script src="js/builder.js" defer></script>
"""
