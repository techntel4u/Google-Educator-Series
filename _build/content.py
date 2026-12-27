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

# Subject examples for the vibe coding page: (subject, colour, tool name, summary, prompt).
# Text in {curly brackets} is highlighted on the page as the part to change.
SUBJECT_EXAMPLES = [
    ("Maths", "green", "Balance the Equation", "Learners solve equations by doing the same thing to both sides.", "Build an interactive tool called \"Balance the Equation\" for {Year 8} maths students learning to {solve linear equations such as 3x + 5 = 20}. Show the equation on a set of balance scales. Students choose an operation (add, subtract, multiply or divide), type a number, and it is applied to both sides. Write out each line of working as they go. A common mistake is changing only one side, so make it clear that both sides change together. If a step is correct but doesn't help, let them carry on and offer a hint button. Include 10 equations that get harder, all with whole-number answers, and check each answer by substituting it back in. Use UK spelling, large text and buttons that work on a phone, tablet or laptop."),
    ("Science", "blue", "Particle Explorer", "A temperature slider melts, boils and cools a box of particles.", "Build an interactive simulation called \"Particle Explorer\" for {Year 7} science students learning about {solids, liquids and gases}. Show a box of water particles and a temperature slider from -50°C to 150°C. Below 0°C the particles vibrate in a regular pattern, between 0°C and 100°C they touch but slide past each other, and above 100°C they spread out and move quickly. Mark the melting point and boiling point on the slider. A common mistake is thinking the particles themselves get bigger when heated, so keep every particle the same size and point this out. Add a sentence under the box that updates to explain what is happening. Finish with four quick questions with instant feedback. Use UK spelling, large text and controls that work by touch."),
    ("History", "red", "Cause Sorter", "Learners sort causes, then argue which mattered most.", "Build an interactive card sort called \"Cause Sorter\" for {Year 7} history students studying {why William won the Battle of Hastings in 1066}. Show eight short cause cards that students move into three columns: Leadership, Luck and Preparation. Let them tap a card and then tap a column, as well as drag. Some cards could fit more than one column, so don't mark choices right or wrong. Ask students to type one sentence explaining where they put each card. Then ask them to choose the most important cause and complete a paragraph using sentence starters. Add an Edit Cards button so I can check and change the wording of every card before the lesson, and a Print button for the finished work. Use UK spelling and large, clear text."),
    ("Geography", "green", "Flood Risk Simulator", "Change the rain and the land, and watch the river respond.", "Build an interactive simulation called \"Flood Risk Simulator\" for {Year 9} geography students learning about {why rivers flood}. Show a simple river valley with four sliders: Rainfall, Steepness of the land, Trees, and Buildings and roads. As the sliders move, change the river level in the picture and draw a simple graph of river level over time. More rain, steeper land and more buildings should make the river rise faster and higher, and more trees should slow it down. Say on screen that this is a simplified model. Add three challenges, such as \"Keep the town dry in heavy rain without moving the houses\", and ask students to explain what they changed and why. Use UK spelling, large text and sliders that work by touch."),
    ("RE", "yellow", "Same and Different", "A comparing tool that uses your own wording.", "Build an interactive comparing tool called \"Same and Different\" for {Year 8} religious education students comparing {places of worship in two religions}. Give me a teacher set-up screen where I type the two headings and up to 12 statements, and choose whether each one belongs to the first, the second or both. Do not write any statements about the religions yourself. In student view, show a large two-circle Venn diagram and let students tap a statement and then tap where it belongs. When they check their answers, show which to look at again. Finish by asking them to write one similarity and one difference in full sentences. Keep the tone respectful, use neutral colours and plain labels, and use UK spelling with large text."),
    ("MFL", "blue", "Café Conversation", "Order food and drink, hear it spoken, and build a dialogue.", "Build an interactive speaking practice tool called \"Café Conversation\" for {Year 8} students learning {French}. The topic is {ordering food and drink}. Show a chat between a waiter and the student. The waiter says a short line, and the student chooses the best of three replies. Add a Listen button to each line that uses the browser's built-in text-to-speech in the right language, with a slower speed option. Add a Show English button that is off to start with. If a reply doesn't fit, explain why in simple English and let them try again. At the end, show the whole conversation so pairs can read it aloud, then hide some words so they can say it from memory. Use UK spelling for the English and large text."),
    ("English", "red", "Sentence Stretcher", "Turn a plain sentence into a better one, one step at a time.", "Build an interactive writing tool called \"Sentence Stretcher\" for {Year 7} English students learning to {write more descriptive sentences}. Start with a plain sentence such as \"The dog ran.\" Give students buttons for When, Where, How, Stronger verb and Simile. Each button opens a box with a short tip where students type their own words, and the new part appears in the sentence in its own colour. Don't write the words for them. Show the original and the new sentence one above the other. A common mistake is adding too many adjectives, so include a \"Read it aloud\" step that asks which word they could remove. Let them save five sentences and copy them all at once. Include 10 starter sentences. Use UK spelling and large text."),
    ("Drama", "yellow", "Scene Starter", "Random characters, places and problems for quick improvisation.", "Build a tool called \"Scene Starter\" for {Year 9} drama students practising {improvisation in pairs}. A large button picks a random character for each student, a place, a problem and an emotion. Let students lock any part they like and pick the rest again. Add two timers that I can adjust: 60 seconds to plan and 2 minutes to perform, with a clear message when the time is up. After each scene, show three questions for the audience about voice, movement and staying in character. Include at least 15 choices for each part, all suitable for a school, and an Edit button so I can add my own. Use very large, high-contrast text that can be read from the back of a hall, and UK spelling."),
    ("TAs and SEN support", "green", "Now, Next, Then", "A calm visual board for breaking a task into steps.", "Build a simple visual board called \"Now, Next, Then\" for a teaching assistant supporting {one student in a mainstream lesson}. Show three large cards labelled Now, Next and Then. I can type a short task on each card and choose a simple picture for it from a set you draw. Add a timer to the Now card that shows time shrinking as a coloured shape, with an option to hide the numbers. A large Done button moves the cards along and shows a short, calm message. Add a \"I need help\" button and an \"I need a break\" button. Use soft colours, no flashing, no sudden sounds and very little text. Don't ask for the student's name or any personal details. Make it work well on a tablet and use UK spelling."),
    ("Any subject", "blue", "Retrieval Grid", "Paste in your own questions for a quick starter activity.", "Build a starter activity called \"Retrieval Grid\" for {any class}. Give me a set-up screen where I paste nine questions and answers, one pair per line, with the question and answer separated by a | symbol. Show the questions in a 3 by 3 grid with 1, 2 or 3 points on each row. When I tap a square, show the question in large text, then a Show Answer button. Let me give the points to Team A or Team B and keep the score at the top. Grey out squares that have been used. Add a Shuffle button and a Reset button, and include one sample set about {study skills} so I can see how it works. Use large, high-contrast text for a classroom screen and UK spelling."),
]

# (example, colour, title, summary, prompt with its sample text). {braces} become highlighted blanks.
NEED_EXAMPLES = [
  ('Three skill levels', 'green', 'GCSE Biology', "Copy the prompt, then replace the words in the brackets to match whatever you're teaching in subsequent lessons.", 'Generate three different versions of a GCSE {[Subject, example: Biology]} task about {[Topic, example: photosynthesis]} for my {[Year Group, example: Year 10]} class.\n\nLevel 1: Make this for a student working on {[Skill 1, example: recalling the word equation for photosynthesis]}. Use very simple sentences.\n\nLevel 2: Make this for a student working on {[Skill 2, example: explaining how light intensity affects the rate of photosynthesis]}.\n\nLevel 3: Make this an exam-style problem for a student working on {[Skill 3, example: using experiment results to explain limiting factors]}.\n\nKeep the reading level accessible so my students can read the words on their own, allowing them to focus on the subject skills. Add a short mark scheme for each level.'),
  ('Reading well below age', 'blue', 'Year 10 History', 'A source summary at a lower reading age.', "Rewrite this Year 10 History source summary at a reading age of 9. Keep every date, name and cause. Use one idea per sentence.\n\nSource summary:\nIn January 1923, French and Belgian troops occupied the Ruhr, Germany's main industrial region, after Germany fell behind with its reparations payments. The German government, led by Chancellor Wilhelm Cuno, responded with a policy of passive resistance: workers went on strike and refused to cooperate with the occupying forces. With production falling and less money coming in from taxes, the government printed more banknotes to support the striking workers, which made existing inflation far worse. By November 1923, German money was almost worthless. Gustav Stresemann, who became Chancellor in August, called off passive resistance in September and introduced a new currency, the Rentenmark, in November."),
  ('Dyslexia-friendly layout', 'green', 'Year 8 English', 'A homework sheet that is easier to follow.', 'Reformat this Year 8 English homework sheet with short paragraphs, numbered instructions, one task per line, key words in bold, no italics and plenty of white space.\n\nHomework sheet:\nFor homework this week you need to reread the opening of A Christmas Carol, paying close attention to how Dickens describes Scrooge, and then find three quotations which show that he is a cold or selfish character and copy them into your book with quotation marks. Underneath each quotation write two or three sentences explaining what it suggests about Scrooge, using the words suggests, implies or conveys, and try to pick out one simile or adjective and comment on its effect. When you have finished, check your spelling and punctuation, underline your title and date, and bring your book to the lesson on Thursday, because we will be using your quotations to plan an essay.'),
  ('Literal language', 'yellow', 'Year 9 practical', 'Instructions with no idioms.', "Rewrite these Year 9 practical instructions with no idioms or figurative language. Number every step and say exactly what to do and when to stop.\n\nPractical instructions:\nToday we're getting to the bottom of how to separate salt from rock salt. Goggles on from the word go, no ifs or buts. Give your rock salt a good bashing with the pestle and mortar, then pop it in a beaker with 50 ml of warm water and stir like mad for two minutes. Run the mixture through the filter paper and let gravity do the heavy lifting. Tip the liquid that comes through into an evaporating basin and warm it over a gentle flame. Keep your eyes peeled, because it can spit. When most of the water has gone, knock the heat on the head and leave the rest to dry out on its own."),
  ('Attention and working memory', 'red', 'Year 11 Business', 'A case study in short chunks.', 'Break this Year 11 Business case study task into five short chunks, each with a checkbox and a time guide.\n\nCase study task:\nBean There is a small independent café with one branch and six staff. Sales have fallen by 15% in the last year since a national coffee chain opened on the same street. The owner, Priya, has £10,000 to invest and is choosing between two options: launching a mobile app for ordering and loyalty rewards, or refurbishing the café to create more seating. Read the case study and identify two problems the business faces. Explain one advantage and one disadvantage of each option. Then recommend which option Priya should choose, and justify your answer using evidence from the case study.'),
  ('Higher attainers', 'blue', 'Year 9 Geography', 'An extended version with counter-arguments.', 'Take this Year 9 Geography text and write an extended version with two counter-arguments and a question asking which is stronger and why.\n\nGeography text:\nSea walls are the best way to protect the coast from erosion. They are strong barriers, usually made of concrete, built along the shoreline. A sea wall reflects the energy of the waves back out to sea, which stops them wearing away the cliffs behind it. This protects homes, roads and businesses. Many sea walls also have a promenade on top, which can attract tourists. Although they are expensive, sea walls can last for many years, so they are worth the money.'),
  ('New to English', 'green', 'Year 7 Science', 'A key word list with translations.', 'Create a key vocabulary list for this Year 7 topic with simple definitions, the Punjabi or Urdu translation, and a sentence using each word.\n\nTopic: solids, liquids and gases\nEverything around us is made of tiny particles. In a solid, the particles are packed closely together and vibrate in fixed positions, so a solid keeps its shape. In a liquid, the particles are still close together but can move past each other, so a liquid can flow. In a gas, the particles are far apart and move quickly in all directions, so a gas fills its container. When a solid is heated, it can melt and become a liquid. When a liquid is heated, it can evaporate and become a gas.'),
]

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
     "body": "<p>Now make something for your own subject. Choose your subject to see an example, copy the prompt and paste it into Canvas. The highlighted parts are the bits to change for your class.</p>",
     "subjects": SUBJECT_EXAMPLES,
     "after": "<h4>Start from your own idea</h4><p>Use the <a href=\"../prompt-builder.html\">Prompt Builder</a> to fill in the blanks, copy the finished prompt and paste it into Canvas. If you would rather write it yourself, here is the framework.</p>",
     "prompts": ["Build an interactive [TOOL TYPE] called \"[TOOL NAME]\" for [YEAR GROUP] [SUBJECT] students learning about [TOPIC]. The key idea I want students to understand is [KEY IDEA], and a common mistake they make is [MISCONCEPTION]. Students should be able to [WHAT THEY DO] using [CONTROLS]. As they do this, show [WHAT THEY SEE]. When students [ACTION], give feedback that [FEEDBACK STYLE]. Finish with [LEARNING CHECK]. Write all text so a [AGE]-year-old could follow it, using UK spelling. Keep the layout clean and simple, with large buttons that work on [DEVICE]."]},
    {"title": "Test it and talk back", "time": "8 minutes",
     "body": "<p>Use your tool the way a student would. Then ask for one change at a time and test again.</p>",
     "prompts": ["Make all the text and buttons bigger so it's readable on the classroom display.", "The [SLIDER OR BUTTON] doesn't update the [DIAGRAM OR CHART]. Fix it so it changes straight away.", "Add a reset button that puts everything back to the start.", "Check it works on a phone held upright and on a tablet, and fix anything that overlaps."],
     "tip": "If a change breaks something, ask Gemini to undo the last change rather than starting again."},
    {"title": "Create a 3D simulation prompt",
     "body": "<p>Paste this into Gemini. Then copy the prompt it writes and paste that into Canvas to build the simulation.</p>",
     "prompts": ["Act as an expert prompt engineer. Use the PARTS framework (Persona, Aim, Recipients, Theme, and Structure) to create an effective prompt for a teacher who wants to create a 3D simulation of a GCSE topic that you pick at random. Keep the prompt generic so it can easily be adapted. Present it as one paragraph."]},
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
    {"title": "Follow the live demo",
     "body": "<p>Open <a href=\"https://gemini.google.com\" target=\"_blank\" rel=\"noopener\">gemini.google.com</a>, start a new chat and paste these in one at a time, in the same chat.</p>",
     "prompts": [
       ("Starting text", "Water evaporates from oceans, lakes and rivers when it is heated by the Sun, turning from a liquid into water vapour. As the vapour rises, it cools and condenses into tiny droplets that form clouds. When the droplets join together and become heavy, they fall as precipitation, such as rain, sleet or snow. The water then flows over the land as surface run-off or soaks into the ground, eventually returning to the sea, where the cycle begins again."),
       ("Three reading ages", "Rewrite this KS3 science paragraph on the water cycle for three groups of Year 7 students, at reading ages 8, 11 and 14.\n\nKeep the science the same in all three.\n\nFor the reading age 8 version, use short sentences, bold the key words, and add a glossary with a simple picture idea for each word."),
       ("Make a resource", "Put the three versions into a table with a column where students answer two questions in their own words.")
     ]},
    {"title": "Same question, two answers",
     "body": "<p>Ask this in a normal chat. Then start a new chat, turn on <strong>Guided Learning</strong> from the tools menu and ask it again. Compare the two answers.</p>",
     "prompts": ["I am 9 years old. Tell me about the Romans in Scotland"],
     "tip": "Always state the learner's age when you use Guided Learning."},
    {"title": "Visualise it",
     "body": "<p>Use Gemini to help visualise something that might be too abstract for a learner.</p>",
     "prompts": ["Help me to visualise what the centre of Ancient Rome would have looked like"]},
    {"title": "Have a go",
     "body": "<p>Start with the GCSE Biology prompt, or choose another example from the list. The others come with a short sample text so you can try them straight away. Swap it for your own text when you're ready. Never put a student's name or diagnosis in a prompt. Describe the need instead.</p>",
     "picker": ("Choose an example", None),
     "subjects": NEED_EXAMPLES},
    {"title": "Level a text three ways",
     "body": "<p>Paste in a passage and ask for versions at different reading levels.</p>",
     "prompts": ["Rewrite the passage below in three versions for [YEAR GROUP] [SUBJECT]: one for a reading age of [LOWER AGE], one at the original level, and one with extra challenge. Keep the same key facts in every version. Under each version, add two comprehension questions that only use that version's text.\n\n[PASTE YOUR TEXT]"]},
    {"title": "Add SEN support",
     "body": "<p>Ask for changes that remove barriers without lowering the challenge.</p>",
     "prompts": ["Adapt the simplest version for a student with [NEED, e.g. dyslexia, ADHD, working memory difficulties]. Break it into short chunks with a heading for each, add a key words box with simple definitions, and turn the questions into a mix of multiple choice and sentence starters. Keep the learning objective the same: [OBJECTIVE]."]},
    {"title": "Support students learning English",
     "body": "<p>Create a vocabulary sheet for students who are new to English.</p>",
     "prompts": ["Create a vocabulary sheet for this text for a student whose first language is [LANGUAGE]. List the ten most important words, with a simple English definition, the word in [LANGUAGE], and an example sentence. Then give three sentence frames they can use to answer the questions."],
     "tip": "Ask a colleague or student who speaks the language to check any translations before you use them."},
    {"title": "Check what changed",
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
