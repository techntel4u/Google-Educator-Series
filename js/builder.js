// Prompt Builder: turns the form into a Gemini Canvas prompt.
(function () {
  function $(id) { return document.getElementById(id); }
  function val(id) { var el = $(id); return el ? el.value.trim().replace(/[.\s]+$/, '') : ''; }
  function checked(name) {
    return Array.prototype.slice.call(document.querySelectorAll('input[name="' + name + '"]:checked')).map(function (i) { return i.value; });
  }
  function list(items) {
    if (items.length <= 1) return items.join('');
    return items.slice(0, -1).join(', ') + ' and ' + items[items.length - 1];
  }
  function esc(s) { return s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); }

  // Each part is [text, isMissing]
  function part(value, placeholder) { return value ? [value, false] : ['[' + placeholder + ']', true]; }
  function render(parts, outId, meterId, core) {
    var htmlOut = '', plain = '';
    parts.forEach(function (p) {
      if (typeof p === 'string') { htmlOut += esc(p); plain += p; }
      else { htmlOut += p[1] ? '<span class="missing">' + esc(p[0]) + '</span>' : esc(p[0]); plain += p[0]; }
    });
    $(outId).innerHTML = htmlOut;
    $(outId).dataset.plain = plain;
    var done = core.filter(function (x) { return !!x; }).length;
    $(meterId).textContent = done + ' of ' + core.length + ' key parts filled in';
  }

  // ---------- Student tool ----------
  var yearToAge = function (y) {
    if (!y) return '';
    if (y === 'Reception') return '5';
    if (y === 'Adult learners') return 'adult';
    var n = parseInt(y.replace('Year ', ''), 10);
    return String(n + 5);
  };

  function toolType() {
    var t = $('toolType').value;
    if (t === '__other') return val('toolTypeOther');
    return t ? t.toLowerCase().replace(/^interactive /, '') : '';
  }

  function buildStudent() {
    var tool = toolType(), name = val('toolName'), year = val('yearGroup'), subject = val('subject'),
        topic = val('topic'), key = val('keyIdea'), mis = val('misconception'), doT = val('doText'),
        see = val('seeText'), explain = val('explainText'), fb = val('feedbackStyle'), check = val('learningCheck'),
        board = val('examBoard'), age = val('age'), controls = checked('controls'), support = checked('support'),
        devices = checked('device');

    var p = [];
    p.push('Build an interactive ', part(tool, 'TOOL TYPE'));
    p.push(' called "', part(name, 'TOOL NAME'), '" for ');
    var who = year && subject ? year + ' ' + subject : (year || subject);
    p.push(part(who, 'YEAR GROUP AND SUBJECT'));
    p.push(year === 'Adult learners' ? ' learning about ' : ' students learning about ', part(topic, 'TOPIC'), '.');

    p.push('\n\nThe key idea I want students to understand is that ', part(key.replace(/^that\s+/i, ''), 'KEY IDEA'));
    p.push(mis ? ', and a common mistake they make is ' + mis + '.' : '.');

    p.push('\n\nStudents should be able to ', part(doT, 'WHAT STUDENTS DO'));
    p.push(controls.length ? ' using ' + list(controls) + '.' : '.');
    p.push(' As they do this, show ', part(see, 'WHAT STUDENTS SEE'), '.');
    if (explain) p.push(' Underneath, add ' + explain + ', updating as things change.');

    var extra = [];
    if (fb) extra.push('Give feedback that ' + fb + '.');
    if (check) extra.push('Finish with ' + check + '.');
    if (extra.length) p.push('\n\n' + extra.join(' '));

    var agePhrase = age === 'adult' ? 'an adult learner' : (age ? (/^(8|11|18)/.test(age) ? 'an ' : 'a ') + age + '-year-old' : null);
    p.push('\n\nWrite all text so ');
    p.push(agePhrase ? agePhrase : part('', 'AGE'));
    if (!agePhrase) p.push('-year-old');
    p.push(' could follow it, using UK spelling' + (board ? ' and ' + board + ' terms where they fit.' : '.'));
    support.forEach(function (s) { p.push(' ' + window.SUPPORT_TEXT[s] + '.'); });
    p.push(devices.length
      ? ' Keep the layout clean and simple, with large buttons that work on ' + list(devices) + '.'
      : ' Keep the layout clean and simple, with large, clear buttons.');

    render(p, 'output-student', 'meter-student', [tool, name, year, subject, topic, key, doT, see]);
  }

  var form = $('student-form');
  form.addEventListener('input', buildStudent);
  form.addEventListener('change', function (ev) {
    if (ev.target.id === 'yearGroup') $('age').value = yearToAge(ev.target.value);
    if (ev.target.id === 'toolType') $('toolTypeOtherWrap').hidden = ev.target.value !== '__other';
    buildStudent();
  });
  $('student-clear').addEventListener('click', function () {
    form.reset(); $('toolTypeOtherWrap').hidden = true; buildStudent();
  });

  var EXAMPLES = {
    maths: { toolType: 'Interactive graph', toolName: 'Straight Line Lab', yearGroup: 'Year 8', subject: 'Maths', topic: 'y = mx + c',
      keyIdea: 'm controls how steep the line is and c moves it up or down', misconception: 'thinking c changes the slope',
      doText: 'change m from -5 to 5 and c from -10 to 10, then match their line to a target line', controls: ['sliders'],
      seeText: 'a coordinate grid with the line redrawing live and its equation written above it',
      feedbackStyle: 0, learningCheck: 0, device: ['Chromebooks'] },
    history: { toolType: 'Drag and drop sorter', toolName: 'Why Did War Break Out?', yearGroup: 'Year 9', subject: 'History', topic: 'the causes of the First World War',
      keyIdea: 'some causes built up over years while one event acted as the trigger', misconception: 'thinking the assassination of Franz Ferdinand caused the war on its own',
      doText: 'sort ten cause cards, each with a one-line description, into long-term, short-term and trigger columns', controls: ['drag and drop cards'],
      seeText: 'the three columns filling up, with a counter showing how many cards are placed correctly',
      feedbackStyle: 1, learningCheck: 2, examBoard: 'AQA', support: ['keywords'], device: ['Chromebooks'] },
    geography: { toolType: 'Slider simulator', toolName: 'Flood Risk Simulator', yearGroup: 'Year 10', subject: 'Geography', topic: 'river flooding and storm hydrographs',
      keyIdea: 'land use and soil conditions change how quickly rain reaches a river', misconception: 'thinking heavy rain is the only reason rivers flood',
      doText: 'predict whether the river will flood, then change rainfall, how built-up the area is, forest cover and how wet the soil already is', controls: ['sliders', 'a predict box before they test'],
      seeText: 'a river cross-section that fills and overflows, next to a storm hydrograph that labels lag time and peak discharge',
      feedbackStyle: 0, learningCheck: 3, device: ['Chromebooks', 'the classroom display'] },
    science: { toolType: 'Slider simulator', toolName: 'Photosynthesis Explorer', yearGroup: 'Year 7', subject: 'Biology', topic: 'photosynthesis',
      keyIdea: 'plants need the right amount of light, water and carbon dioxide to grow well', misconception: 'thinking more of everything is always better',
      doText: 'change sunlight, water and CO2 from 0 to 100%', controls: ['sliders'],
      seeText: 'an animated plant that grows taller and greener near the best levels (around 70 to 90% for each), and wilts or yellows when levels are too low or too high',
      explainText: 'a short live explanation of what is happening to the plant and why', feedbackStyle: 0, learningCheck: 0, device: ['Chromebooks'] }
  };

  document.querySelectorAll('[data-example]').forEach(function (b) {
    b.addEventListener('click', function () {
      var ex = EXAMPLES[b.getAttribute('data-example')];
      form.reset(); $('toolTypeOtherWrap').hidden = true;
      Object.keys(ex).forEach(function (k) {
        var v = ex[k];
        if (Array.isArray(v)) {
          var name = k;
          v.forEach(function (x) {
            var cb = form.querySelector('input[name="' + name + '"][value="' + x + '"]');
            if (cb) cb.checked = true;
          });
        } else if (typeof v === 'number') {
          var sel = $(k); sel.selectedIndex = v + 1;
        } else if ($(k)) { $(k).value = v; }
      });
      $('age').value = yearToAge(ex.yearGroup);
      buildStudent();
      showToast('Example loaded. Change anything you like.');
    });
  });

  // ---------- Teacher tool ----------
  function buildTeacher() {
    var name = val('tName'), who = val('tWho'), input = val('tInput'), button = val('tButton'),
        does = val('tDoes'), layout = val('tLayout'), extra = val('tExtra'), finish = checked('tFinish');
    var p = ['Build a web tool called "', part(name, 'TOOL NAME'), '" for ', part(who, 'WHO USES IT'), '. It should have ',
      part(input, 'WHAT GOES IN'), '. When I press "', part(button, 'BUTTON LABEL'), '", it should ', part(does, 'WHAT IT DOES'),
      ' and show the results as ', part(layout, 'LAYOUT'), '.'];
    if (extra) p.push(' For each result, also ' + extra + '.');
    if (finish.length) p.push(' Add buttons to ' + list(finish) + '.');
    p.push(' Keep the design simple, with clear headings for each section, and use UK spelling.');
    render(p, 'output-teacher', 'meter-teacher', [name, who, input, button, does, layout]);
  }
  var tform = $('teacher-form');
  tform.addEventListener('input', buildTeacher);
  tform.addEventListener('change', function (ev) {
    if (ev.target.id === 'tIdea' && ev.target.value) $('tDoes').value = ev.target.value;
    buildTeacher();
  });
  $('teacher-clear').addEventListener('click', function () { tform.reset(); buildTeacher(); });

  // Copy buttons
  ['student', 'teacher'].forEach(function (k) {
    $('copy-' + k).addEventListener('click', function () {
      var out = $('output-' + k);
      var missing = !!out.querySelector('.missing');
      copyText(out.dataset.plain, this);
      if (missing) setTimeout(function () { showToast('Copied. Fill in the yellow parts in Gemini.'); }, 400);
    });
  });

  // On smaller screens, a floating button jumps to the prompt
  var jump = document.createElement('button');
  jump.type = 'button'; jump.className = 'btn btn-primary jump-prompt'; jump.textContent = 'See my prompt';
  document.body.appendChild(jump);
  function activeOutput() {
    var panel = document.querySelector('.tabpanel:not([hidden])');
    return panel ? panel.querySelector('.output-card') : null;
  }
  jump.addEventListener('click', function () {
    var o = activeOutput(); if (o) o.scrollIntoView({ behavior: 'smooth', block: 'start' });
  });
  function updateJump() {
    var o = activeOutput();
    if (!o) { jump.classList.remove('show'); return; }
    var r = o.getBoundingClientRect();
    var visible = r.top < window.innerHeight && r.bottom > 0;
    jump.classList.toggle('show', !visible && window.scrollY > 200);
  }
  window.addEventListener('scroll', updateJump, { passive: true });
  window.addEventListener('resize', updateJump);
  document.querySelectorAll('[role="tab"]').forEach(function (t) { t.addEventListener('click', function () { setTimeout(updateJump, 50); }); });

  buildStudent();
  buildTeacher();
  updateJump();
})();
