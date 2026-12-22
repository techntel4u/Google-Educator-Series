# Workshop content for the Google AI Educator Series site.
# Prompts use [SQUARE BRACKETS] for the parts staff replace.

ICONS = {
    "spark": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 2c.6 4.8 2.2 6.9 7 8-4.8 1.1-6.4 3.2-7 8-.6-4.8-2.2-6.9-7-8 4.8-1.1 6.4-3.2 7-8z"/><path d="M19 17l.5 2 2 .5-2 .5-.5 2-.5-2-2-.5 2-.5z"/></svg>',
    "code": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7l-5 5 5 5"/><path d="M16 7l5 5-5 5"/><path d="M13.5 4l-3 16"/></svg>',
    "check": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 3h6v3H9z"/><path d="M9 13l2 2 4-4"/></svg>',
    "puzzle": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 3h4v2a2 2 0 104 0V3h3v7h-2a2 2 0 100 4h2v7h-7v-2a2 2 0 10-4 0v2H3v-7h2a2 2 0 100-4H3V3h7z"/></svg>',
    "layers": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l9 5-9 5-9-5 9-5z"/><path d="M3 13l9 5 9-5"/><path d="M3 17.5l9 5 9-5"/></svg>',
    "book": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 5a2 2 0 012-2h5a2 2 0 012 2v16a2 2 0 00-2-2H3z"/><path d="M21 5a2 2 0 00-2-2h-5a2 2 0 00-2 2v16a2 2 0 012-2h7z"/></svg>',
    "tool": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="4" width="18" height="14" rx="2"/><path d="M8 21h8"/><path d="M7 9h4M7 13h7"/><circle cx="16" cy="9" r="1.5"/></svg>',
}

GEMINI = "https://gemini.google.com"
SERIES = "https://edu.google.com/intl/ALL_uk/learning-center/google-ai-educator-series/"
LIBRARY = "https://services.google.com/fh/files/misc/google_ai_educator_series_ges_content_library.pdf"
FAC_GUIDE = "https://services.google.com/fh/files/misc/google_ai_educator_series_k12_facilitator_guide.pdf"
GEMINI_HELP = "https://support.google.com/gemini"
NOTEBOOK = "https://notebooklm.google.com"
ALL_SESSIONS = "https://educertifications.google/google-ai-educator-series"
CERTS = "https://edu.google.com/intl/ALL_uk/learning-center/certifications/"
GEMINI_EDU = "https://edu.google.com/intl/ALL_uk/ai/gemini-for-education/"
NOTEBOOK_EDU = "https://edu.google.com/intl/ALL_uk/ai-gemini-notebook/"
USE_CASES = "https://edu.google.com/intl/ALL_uk/resources/ai-for-k-12-educators/"
COMMUNITIES = "https://edu.google.com/intl/ALL_uk/for-educators/communities/"
FAQ = "https://edu.google.com/intl/ALL_uk/learning-center/frequently-asked-questions/"

WORKSHOPS = [
 {
  "slug": "gemini-for-education",
  "ges": "ges1",
  "title": "Introduction to Gemini for Education",
  "colour": "blue",
  "icon": "spark",
  "category": "Foundational",
  "band": "All phases",
  "summary": "Let Gemini take on the heavy lifting in planning, such as scaffolds and analogies, so you have more time for what already works.",
  "intro": [
    "This session looks at the jobs that eat your planning time and hands some of them to Gemini. You'll build a scaffold and an analogy for a topic you teach, then learn to talk back to Gemini until the result is right.",
    "Have a topic from your next fortnight of teaching in mind before you start."
  ],
  "activities": [
    {"title": "Open Gemini and get set up", "time": "3 minutes",
     "body": "<ol><li>Go to <a href=\"https://gemini.google.com\" target=\"_blank\" rel=\"noopener\">gemini.google.com</a>.</li><li>Check you are signed in with your school Google account. Your initial or photo appears in the top right corner.</li><li>Start a new chat.</li></ol>",
     "tip": "Use your school account, not a personal one. Gemini for Education gives you extra data protection when you are signed in through school."},
    {"title": "Find your bottleneck", "time": "5 minutes",
     "body": "<p>Tell Gemini where your planning time goes and ask for ideas. Replace the parts in brackets.</p>",
     "prompts": ["I teach [SUBJECT] to [YEAR GROUP]. The part of planning that takes me longest is [TASK, e.g. making differentiated worksheets]. Suggest ways Gemini could take on some of that work, with an example prompt for each one."]},
    {"title": "Build a scaffold", "time": "8 minutes",
     "body": "<p>Pick a task students often find hard to start. Ask Gemini for a scaffold you could hand out tomorrow.</p>",
     "prompts": ["Act as an experienced [SUBJECT] teacher. My [YEAR GROUP] class is working on [TASK]. Create a step-by-step scaffold that helps them get started, with sentence starters for each step and a short checklist they can tick off. Keep the language suitable for a [AGE]-year-old."]},
    {"title": "Explain it with an analogy", "time": "5 minutes",
     "body": "<p>Analogies help students hold on to abstract ideas. Ask for several and pick the one that fits your class.</p>",
     "prompts": ["Give me four different analogies to explain [CONCEPT] to [YEAR GROUP] students. For each one, say where the analogy breaks down so I can point that out to the class."]},
    {"title": "Talk back to Gemini", "time": "5 minutes",
     "body": "<p>The first answer is a draft. Reply in the same chat to shape it. Try one or two of these follow-ups on your scaffold.</p>",
     "prompts": ["Make it shorter and put the steps in a table.", "Rewrite this for a student with a reading age of [AGE].", "Add a challenge question for students who finish early.", "Change the examples so they link to [LOCAL CONTEXT OR STUDENT INTEREST]."],
     "tip": "A good prompt usually says who Gemini should act as, what the task is, who it's for and what format you want back."}
  ],
  "explore": [
    ("Gemini", GEMINI, "Open Gemini with your school account."),
    ("Gemini Help Centre", GEMINI_HELP, "Google's guides to Gemini features and settings."),
    ("Introduction to Gemini Notebook (goo.gle/ges2)", "https://goo.gle/ges2", "Another foundational badge, on working with your own sources."),
    ("Create classroom-ready instructional materials (goo.gle/ges60)", "https://goo.gle/ges60", "A follow-on badge for turning ideas into finished resources."),
  ],
  "related": ["vibe-coding", "adapt-materials"],
 },
 {
  "slug": "vibe-coding",
  "ges": "ges3",
  "title": "Introduction to Vibe Coding with Gemini",
  "colour": "green",
  "icon": "code",
  "category": "Foundational",
  "band": "All phases",
  "summary": "Describe a tool in plain English and Gemini Canvas builds it. No coding knowledge needed.",
  "intro": [
    "Vibe coding means describing the tool you want, what it should do and how it should look, and letting Gemini Canvas write the code. You'll leave with something you built yourself, such as an interactive chart, a practice simulator or a name picker.",
    "The Prompt Builder on this site does most of the hard thinking for you. Keep it open in another tab."
  ],
  "activities": [
    {"title": "Open Canvas", "time": "2 minutes",
     "body": "<ol><li>Go to <a href=\"https://gemini.google.com\" target=\"_blank\" rel=\"noopener\">gemini.google.com</a> and start a new chat.</li><li>Choose <strong>Canvas</strong> from the tools menu under the chat box.</li><li>Anything you ask for now opens in a Canvas window beside the chat, with a preview of the working tool.</li></ol>"},
    {"title": "Warm up with a quick build", "time": "5 minutes",
     "body": "<p>Start with something small so you can see how Canvas works. Pick one of these prompts, paste it in, then press the preview button when it finishes. Try another if you have time.</p>",
     "prompts": [
       ("Random name picker", "Build a random name picker for my classroom. I can paste in a list of student names, press a big Spin button, and one name is picked with a short animation. Picked names are greyed out so nobody is chosen twice until I press Reset. Make the text large enough to read from the back of the room."),
       ("Photosynthesis Explorer", "Build an interactive web page called \"Photosynthesis Explorer\" for secondary school biology students. Include three sliders: Sunlight (0–100%), Water (0–100%), and CO2 (0–100%). Show an animated plant illustration that grows taller and greener as the sliders move toward optimal levels (around 70–90% for each), and wilts or yellows when levels are too low or too high. Add a short live text explanation underneath that updates as the sliders change, explaining what's happening to the plant and why. Keep the layout clean and simple, with labels a 12-year-old could understand."),
       ("Reading Level Adapter", "Build a web tool called \"Reading Level Adapter\" for teachers. It should have a text box where I can paste in a passage of writing, and a button that rewrites the passage into three versions: a simplified version for lower reading ability, a version at the original reading level, and a more challenging/extended version. Display all three side by side. Underneath each version, generate two short comprehension questions based on that specific version text. Keep the design simple and easy to read, with clear headings for each level.")
     ]},
    {"title": "Build your own tool", "time": "15 minutes",
     "body": "<p>Now make something for your own subject. Use the <a href=\"../prompt-builder.html\">Prompt Builder</a> to fill in the blanks, copy the finished prompt and paste it into Canvas. If you would rather write it yourself, here is the framework.</p>",
     "prompts": ["Build an interactive [TOOL TYPE] called \"[TOOL NAME]\" for [YEAR GROUP] [SUBJECT] students learning about [TOPIC]. The key idea I want students to understand is [KEY IDEA], and a common mistake they make is [MISCONCEPTION]. Students should be able to [WHAT THEY DO] using [CONTROLS]. As they do this, show [WHAT THEY SEE]. When students [ACTION], give feedback that [FEEDBACK STYLE]. Finish with [LEARNING CHECK]. Write all text so a [AGE]-year-old could follow it, using UK spelling. Keep the layout clean and simple, with large buttons that work on [DEVICE]."]},
    {"title": "Test it and talk back", "time": "8 minutes",
     "body": "<p>Use your tool the way a student would. Then ask for one change at a time and test again.</p>",
     "prompts": ["Make all the text and buttons bigger so it's readable on the classroom display.", "The [SLIDER OR BUTTON] doesn't update the [DIAGRAM OR CHART]. Fix it so it changes straight away.", "Add a reset button that puts everything back to the start.", "Check it works on a phone held upright and on a tablet, and fix anything that overlaps."],
     "tip": "If a change breaks something, ask Gemini to undo the last change rather than starting again."},
    {"title": "Share it with students", "time": "3 minutes",
     "body": "<ol><li>Press <strong>Share</strong> at the top of the Canvas window and create a public link.</li><li>Post the link in Google Classroom as material or as part of an assignment.</li><li>Open the link on another device first to check it works for students.</li></ol>"}
  ],
  "explore": [
    ("Prompt Builder", "../prompt-builder.html", "Fill in the blanks to write a strong Canvas prompt in a couple of minutes."),
    ("Gemini", GEMINI, "Open Gemini and choose Canvas."),
    ("Build interactive assessment tools, Advanced (goo.gle/ges117)", "https://goo.gle/ges117", "The next step up once you're comfortable with Canvas."),
    ("Gemini Help Centre", GEMINI_HELP, "Search for Canvas to find Google's guide."),
  ],
  "related": ["problem-solving", "assessments"],
 },
 {
  "slug": "assessments",
  "ges": "ges9",
  "title": "Design assessments that capture student thinking",
  "colour": "yellow",
  "icon": "check",
  "category": "Pedagogical",
  "band": "Designed with Years 7 to 9 in mind (US grades 6 to 8)",
  "summary": "Rework a task you already set so it rewards each student's own process, which makes it hard for AI to do the work.",
  "intro": [
    "Trying to catch AI use rarely works. This session takes the other route: design the task so the thinking students show along the way is what earns the marks.",
    "Bring a real assignment you already set. A homework task, a piece of coursework or an end-of-unit question all work well. You'll also see how Gemini Notebook can turn your own notes into revision material."
  ],
  "activities": [
    {"title": "Start with three Gemini prompts", "time": "10 minutes",
     "body": "<p>Open <a href=\"https://gemini.google.com\" target=\"_blank\" rel=\"noopener\">Gemini</a> and turn on Canvas before you paste a prompt, so the result opens as a document you can edit. Pick one prompt, fill in the blanks for your own subject and class, then try another if you have time.</p>",
     "prompts": [
       ("Process-based assessment", "Act as a Lead [Your Subject] Teacher. I want to redesign my standard assessment on [Topic] for Year [Group]. Change this into a 3-step process-based task where pupils must submit: (1) an initial outline, (2) self-editing/metacognition notes on what they changed and why, and (3) a final response."),
       ("Custom mark scheme generator", "Act as an exam board assessor for GCSE/A-Level [Your Subject]. Create a 4-level mark scheme for an assessment evaluating [Skill/Topic]. Ensure it doesn't just mark the final answer, but explicitly evaluates [Specific Process Skill, e.g., evaluating methods, justifying choices, or troubleshooting errors]."),
       ("Metacognitive reflection", "Act as Head of [Your Subject]. Create a 5-point pupil self-assessment checklist and a reflection prompt for Year [Group] working on [Topic]. The checklist must force pupils to explain how they improved their work based on feedback before submitting it.")
     ],
     "tip": "Remember to use Canvas mode. In Gemini, choose Canvas from the tools in the prompt bar before you send the prompt."},
    {"title": "Stress-test your task", "time": "6 minutes",
     "body": "<p>Paste in your assignment and ask Gemini how easily it could be done for a student.</p>",
     "prompts": ["Here is an assignment I set for [YEAR GROUP] [SUBJECT]:\n\n[PASTE YOUR TASK]\n\nHow easily could a student complete this using AI without doing the thinking themselves? Point out which parts are most at risk and which parts already need the student's own input."]},
    {"title": "Redesign around the process", "time": "10 minutes",
     "body": "<p>Ask Gemini to rebuild the task so students show their thinking at each stage.</p>",
     "prompts": ["Redesign this assignment so the marks reward each student's own process. Add checkpoints where students record their decisions, a short reflection on what they changed and why, and one part that links to [SOMETHING PERSONAL OR LOCAL, e.g. their own data, a class trip, a conversation at home]. Keep the same learning objective: [OBJECTIVE]."]},
    {"title": "Make thinking visible", "time": "6 minutes",
     "body": "<p>Create a simple thinking log that students fill in as they work. It gives you evidence of learning that a finished product alone can't.</p>",
     "prompts": ["Create a one-page thinking log for [YEAR GROUP] students working on [TASK]. Include prompts for what they tried first, where they got stuck, what they changed, and how confident they feel, using a 1 to 5 scale. Keep it short enough to fill in during a lesson."]},
    {"title": "Try Gemini Notebook for revision", "time": "8 minutes",
     "body": "<ol><li>Open <a href=\"https://notebooklm.google.com\" target=\"_blank\" rel=\"noopener\">Gemini Notebook</a> and create a new notebook.</li><li>Add a source: your own notes, a scheme of work or a set of slides.</li><li>Ask it to produce revision material that only uses what you uploaded.</li></ol>",
     "prompts": ["Using only these sources, create a revision guide for [TOPIC] with key terms, a short summary of each idea, and ten quiz questions with answers. Show which source each answer comes from."],
     "tip": "Because the notebook only works from the sources you add, students can check every answer against material you gave them."}
  ],
  "explore": [
    ("Create process-based assessments (goo.gle/ges19)", "https://goo.gle/ges19", "The higher education version of this idea, useful for sixth form."),
    ("Create rubrics for assessments (goo.gle/ges20)", "https://goo.gle/ges20", "Build clear marking criteria with Gemini."),
    ("Build interactive assessment tools, Advanced (goo.gle/ges117)", "https://goo.gle/ges117", "Turn your assessment into an interactive tool with Canvas."),
    ("Gemini Notebook for education", NOTEBOOK_EDU, "Google's overview of Gemini Notebook for schools."),
  ],
  "related": ["vibe-coding", "problem-solving"],
 },
 {
  "slug": "problem-solving",
  "ges": "ges11",
  "title": "Design problem solving scenarios that encourage critical thinking",
  "colour": "red",
  "icon": "puzzle",
  "category": "Pedagogical",
  "band": "Designed with Years 10 to 13 in mind (US grades 9 to 12)",
  "summary": "Use Gemini Canvas to build layered scenarios with messy data and competing interests, where there's no quick answer to look up.",
  "intro": [
    "Real problems come with gaps in the data, people who want different things and no single right answer. You'll build a scenario like that for your subject, then turn it into something students can explore in Canvas.",
    "This links closely with metacognition: the last activity gives students questions about how they reached their decision."
  ],
  "activities": [
    {"title": "Build a messy scenario", "time": "8 minutes",
     "body": "<p>Ask Gemini for a scenario with no clean answer.</p>",
     "prompts": ["Create a realistic problem-solving scenario for [YEAR GROUP] [SUBJECT] students on [TOPIC]. Include at least three people or groups with competing interests, some information that is incomplete or contradictory, and a decision students must make and justify. There should be no single correct answer. Write it as a one-page brief."]},
    {"title": "Add messy data", "time": "6 minutes",
     "body": "<p>Give students evidence to sift. Ask for a data set with the kinds of flaws real data has.</p>",
     "prompts": ["Create a small data set to go with this scenario. Include a few missing values, one outlier, and one figure from a source with a clear interest in the outcome. Add a note for me, not students, explaining each problem in the data."]},
    {"title": "Turn it into an interactive scenario", "time": "12 minutes",
     "body": "<p>Open Canvas and ask it to build the scenario as a tool students can work through.</p>",
     "prompts": ["Build an interactive scenario called \"[SCENARIO NAME]\" based on the brief and data above. Students read the brief, open each stakeholder's view, look at the data in a table and chart, then choose a decision. After they choose, show the likely consequences for each stakeholder and ask them to justify their choice in a text box. Keep the design clean, with large buttons that work on Chromebooks."],
     "tip": "Try the scenario yourself and make a decision you think is weak. Check the feedback still makes students think, rather than just telling them they're wrong."},
    {"title": "Add thinking questions", "time": "5 minutes",
     "body": "<p>Finish with questions that make students reflect on how they decided.</p>",
     "prompts": ["Write five metacognition questions students answer after making their decision. They should ask what evidence students trusted most and why, what they ignored, what would change their mind, and how a stakeholder who disagrees would argue back."]}
  ],
  "explore": [
    ("Build student inquiry skills (goo.gle/ges10)", "https://goo.gle/ges10", "A related badge on helping students ask better questions."),
    ("Active problem-solving (goo.gle/ges45)", "https://goo.gle/ges45", "How Gemini's Guided Learning supports students through hard problems."),
    ("Generate tailored scenarios (goo.gle/ges17)", "https://goo.gle/ges17", "The higher education version, handy for sixth form and vocational courses."),
    ("Prompt Builder", "../prompt-builder.html", "Use the Scenario with choices tool type."),
  ],
  "related": ["vibe-coding", "lesson-plan"],
 },
 {
  "slug": "adapt-materials",
  "ges": "ges4",
  "title": "Adapt (level) materials to meet student needs",
  "colour": "blue",
  "icon": "layers",
  "category": "Pedagogical",
  "band": "Google's examples use early years and Key Stage 1. The approach works for any age.",
  "summary": "Create differentiated versions of your materials for students working at different levels, with a focus on SEN.",
  "intro": [
    "You'll take one resource you already use and make versions of it for different readers, then add support for students with SEN and students learning English.",
    "Bring a text, worksheet or set of instructions you use with a mixed class."
  ],
  "activities": [
    {"title": "Level a text three ways", "time": "8 minutes",
     "body": "<p>Paste in a passage and ask for versions at different reading levels.</p>",
     "prompts": ["Rewrite the passage below in three versions for [YEAR GROUP] [SUBJECT]: one for a reading age of [LOWER AGE], one at the original level, and one with extra challenge. Keep the same key facts in every version. Under each version, add two comprehension questions that only use that version's text.\n\n[PASTE YOUR TEXT]"]},
    {"title": "Add SEN support", "time": "8 minutes",
     "body": "<p>Ask for changes that remove barriers without lowering the challenge.</p>",
     "prompts": ["Adapt the simplest version for a student with [NEED, e.g. dyslexia, ADHD, working memory difficulties]. Break it into short chunks with a heading for each, add a key words box with simple definitions, and turn the questions into a mix of multiple choice and sentence starters. Keep the learning objective the same: [OBJECTIVE]."]},
    {"title": "Support students learning English", "time": "6 minutes",
     "body": "<p>Create a vocabulary sheet for students who are new to English.</p>",
     "prompts": ["Create a vocabulary sheet for this text for a student whose first language is [LANGUAGE]. List the ten most important words, with a simple English definition, the word in [LANGUAGE], and an example sentence. Then give three sentence frames they can use to answer the questions."],
     "tip": "Ask a colleague or student who speaks the language to check any translations before you use them."},
    {"title": "Check what changed", "time": "4 minutes",
     "body": "<p>Before you print anything, check nothing important was lost.</p>",
     "prompts": ["Compare the three versions with my original. List any key fact, idea or subject term that is missing or changed in any version, so I can check it."]}
  ],
  "explore": [
    ("Create scaffolds to support reading comprehension (goo.gle/ges6)", "https://goo.gle/ges6", "A related badge on scaffolding reading."),
    ("Create classroom-ready instructional materials (goo.gle/ges60)", "https://goo.gle/ges60", "Turn adapted content into finished resources."),
    ("Prompt Builder", "../prompt-builder.html", "Build a Reading Level Adapter using the teacher tools option."),
    ("Gemini", GEMINI, "Open Gemini with your school account."),
  ],
  "related": ["gemini-for-education", "lesson-plan"],
 },
 {
  "slug": "lesson-plan",
  "ges": "ges8",
  "title": "Create a lesson plan and supporting materials",
  "colour": "green",
  "icon": "book",
  "category": "Pedagogical",
  "band": "Designed with Years 7 to 9 in mind (US grades 6 to 8)",
  "summary": "Use Gemini Canvas to build a lesson that gets students checking claims, weighing up sources and spotting bias.",
  "intro": [
    "You'll plan a lesson where students check claims for themselves, then build the source pack and a simple interactive claim checker to go with it.",
    "Pick a topic in your subject where students meet claims that need checking: a statistic, a historical account, a health claim or an advert."
  ],
  "activities": [
    {"title": "Plan the lesson", "time": "8 minutes",
     "body": "<p>Ask Gemini for a lesson plan built around checking claims.</p>",
     "prompts": ["Plan a [LENGTH, e.g. 50-minute] lesson for [YEAR GROUP] [SUBJECT] on [TOPIC]. The objective is for students to check whether a claim is reliable by looking at who made it, what evidence supports it and what might be left out. Include a starter, a main activity using a pack of sources, and an exit task. Show timings for each part."]},
    {"title": "Make a source pack", "time": "8 minutes",
     "body": "<p>Create sources with different levels of reliability for students to compare.</p>",
     "prompts": ["Create five short fictional sources about [CLAIM] for students to compare. Make them vary in reliability: one from an expert, one with a clear bias, one with out-of-date information, one that uses a misleading statistic, and one that is reliable but incomplete. Label each source clearly as fictional. Add a teacher answer key explaining the strengths and weaknesses of each."],
     "tip": "Always label made-up sources as fictional, so students never mistake them for real ones."},
    {"title": "Build a claim checker in Canvas", "time": "10 minutes",
     "body": "<p>Turn the source pack into an interactive activity.</p>",
     "prompts": ["Build an interactive tool called \"Claim Checker\" using the five sources above. Students read each source, then rate it from 1 to 5 for reliability and choose reasons from a list: who wrote it, evidence, date, bias, missing information. After rating all five, show how their ratings compare with the answer key and explain any big differences. Keep the layout clean, with large buttons that work on Chromebooks."]},
    {"title": "Write an exit ticket", "time": "4 minutes",
     "body": "<p>Finish with a quick check of what students can now do on their own.</p>",
     "prompts": ["Write a three-question exit ticket for this lesson. Give students a new short claim they haven't seen, and ask them to judge how reliable it is and explain why using what they learned today."]}
  ],
  "explore": [
    ("Evaluate resources and claims (goo.gle/ges5)", "https://goo.gle/ges5", "A related badge on judging sources and claims."),
    ("Empowering Digital Citizens with Be Internet Awesome (goo.gle/ges61)", "https://goo.gle/ges61", "Online safety and digital citizenship with Gemini."),
    ("Create classroom-ready instructional materials (goo.gle/ges60)", "https://goo.gle/ges60", "Take your lesson materials further."),
    ("Prompt Builder", "../prompt-builder.html", "Build another interactive activity for the lesson."),
  ],
  "related": ["problem-solving", "assessments"],
 },
]
