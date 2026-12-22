// Shared behaviour: mobile menu, tabs, copy buttons, badge tracker.
(function () {
  // Mobile menu
  var toggle = document.querySelector('.nav-toggle');
  var links = document.querySelector('.nav-links');
  if (toggle && links) {
    toggle.addEventListener('click', function () {
      var open = links.classList.toggle('open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }

  // Toast
  var toastEl;
  window.showToast = function (msg) {
    if (!toastEl) {
      toastEl = document.createElement('div');
      toastEl.className = 'toast';
      toastEl.setAttribute('role', 'status');
      document.body.appendChild(toastEl);
    }
    toastEl.textContent = msg;
    toastEl.classList.add('show');
    clearTimeout(toastEl._t);
    toastEl._t = setTimeout(function () { toastEl.classList.remove('show'); }, 1800);
  };

  // Copy text to clipboard, with a fallback for older browsers
  window.copyText = function (text, btn) {
    function done() {
      if (btn) {
        var old = btn.textContent;
        btn.textContent = 'Copied';
        btn.classList.add('done');
        setTimeout(function () { btn.textContent = old; btn.classList.remove('done'); }, 1600);
      }
      showToast('Prompt copied. Paste it into Gemini.');
    }
    if (navigator.clipboard && window.isSecureContext) {
      navigator.clipboard.writeText(text).then(done, fallback);
    } else { fallback(); }
    function fallback() {
      var ta = document.createElement('textarea');
      ta.value = text; ta.style.position = 'fixed'; ta.style.opacity = '0';
      document.body.appendChild(ta); ta.select();
      try { document.execCommand('copy'); done(); } catch (e) { showToast('Select the text and copy it'); }
      document.body.removeChild(ta);
    }
  };

  document.querySelectorAll('.copy-btn[data-copy]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var target = document.getElementById(btn.getAttribute('data-copy'));
      if (target) copyText(target.innerText.trim(), btn);
    });
  });

  // Subject picker: show only the chosen subject's example prompt.
  // Without JavaScript every example stays visible.
  document.querySelectorAll('[data-subject-picker]').forEach(function (picker) {
    var select = picker.querySelector('select');
    var panels = picker.querySelectorAll('.subject');
    function show() {
      panels.forEach(function (panel) { panel.hidden = panel.id !== select.value; });
    }
    select.addEventListener('change', show);
    show();
  });

  // Tabs (keyboard friendly, linkable with #follow, #badge, #explore)
  var tablist = document.querySelector('[role="tablist"]');
  if (tablist) {
    var tabs = Array.prototype.slice.call(tablist.querySelectorAll('[role="tab"]'));
    function select(tab, focus, push) {
      tabs.forEach(function (t) {
        var on = t === tab;
        t.setAttribute('aria-selected', on ? 'true' : 'false');
        t.tabIndex = on ? 0 : -1;
        document.getElementById(t.getAttribute('aria-controls')).hidden = !on;
      });
      if (focus) tab.focus();
      if (push && history.replaceState) history.replaceState(null, '', '#' + tab.dataset.hash);
    }
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () {
        select(t, false, true);
        var bar = document.querySelector('.tabs-bar');
        if (bar && bar.getBoundingClientRect().top < 57) window.scrollTo({ top: bar.offsetTop - 56, behavior: 'smooth' });
      });
      t.addEventListener('keydown', function (e) {
        var n = null;
        if (e.key === 'ArrowRight') n = tabs[(i + 1) % tabs.length];
        if (e.key === 'ArrowLeft') n = tabs[(i - 1 + tabs.length) % tabs.length];
        if (e.key === 'Home') n = tabs[0];
        if (e.key === 'End') n = tabs[tabs.length - 1];
        if (n) { e.preventDefault(); select(n, true, true); }
      });
    });
    function fromHash() {
      var h = location.hash.replace('#', '');
      var match = tabs.filter(function (t) { return t.dataset.hash === h; })[0];
      select(match || tabs[0], false, false);
    }
    window.addEventListener('hashchange', fromHash);
    fromHash();
    document.querySelectorAll('[data-open-tab]').forEach(function (a) {
      a.addEventListener('click', function (e) {
        var t = tabs.filter(function (x) { return x.dataset.hash === a.getAttribute('data-open-tab'); })[0];
        if (t) { e.preventDefault(); select(t, false, true); window.scrollTo({ top: 0, behavior: 'smooth' }); }
      });
    });
  }

  // Badge tracker, saved in this browser only
  var KEY = 'ges-claimed-badges';
  function load() { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { return {}; } }
  function save(v) { try { localStorage.setItem(KEY, JSON.stringify(v)); } catch (e) {} }
  function paint() {
    var claimed = load();
    document.querySelectorAll('[data-badge-id]').forEach(function (el) {
      el.classList.toggle('is-claimed', !!claimed[el.getAttribute('data-badge-id')]);
    });
    document.querySelectorAll('input[data-claim]').forEach(function (cb) {
      cb.checked = !!claimed[cb.getAttribute('data-claim')];
    });
    var tiles = document.querySelectorAll('.badge-wall > [data-badge-id]');
    var total = tiles.length;
    if (total) {
      var count = 0;
      tiles.forEach(function (el) { if (claimed[el.getAttribute('data-badge-id')]) count++; });
      var c = document.getElementById('badge-count');
      var b = document.getElementById('badge-bar');
      if (c) c.textContent = count + ' of ' + total;
      if (b) b.style.width = (count / total * 100) + '%';
    }
  }
  document.querySelectorAll('input[data-claim]').forEach(function (cb) {
    cb.addEventListener('change', function () {
      var v = load();
      if (cb.checked) v[cb.getAttribute('data-claim')] = true; else delete v[cb.getAttribute('data-claim')];
      save(v); paint();
      if (cb.checked) showToast('Nice one. Badge added to your collection.');
    });
  });
  paint();
})();
