(function () {
  'use strict';
  var EMAIL = 'gnanotherapy@gmail.com';
  var menu = document.getElementById('menu-btn'), nav = document.getElementById('nav');
  function closeMenu() { nav.classList.remove('open'); menu.setAttribute('aria-expanded', 'false'); }
  if (menu && nav) {
    menu.addEventListener('click', function () { menu.setAttribute('aria-expanded', String(nav.classList.toggle('open'))); });
    nav.addEventListener('click', function (e) { if (e.target.closest('a')) closeMenu(); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && nav.classList.contains('open')) { closeMenu(); menu.focus(); } });
  }
  // Theme. Light is the default; the inline head script applies a stored dark
  // choice before first paint. The button stays hidden without JavaScript.
  var themeBtn = document.getElementById('theme-btn');
  if (themeBtn) {
    var root = document.documentElement;
    var label = themeBtn.querySelector('.t-label');
    function paintTheme() {
      var dark = root.getAttribute('data-theme') === 'dark';
      themeBtn.setAttribute('aria-label', dark ? 'Switch to light theme' : 'Switch to dark theme');
      if (label) label.textContent = dark ? 'Light' : 'Dark';
    }
    themeBtn.hidden = false;
    paintTheme();
    themeBtn.addEventListener('click', function () {
      var next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      root.setAttribute('data-theme', next);
      try { localStorage.setItem('gn-theme', next); } catch (e) {}
      paintTheme();
    });
  }

  var year = document.getElementById('year');
  if (year) year.textContent = new Date().getFullYear();

  var stages = {
    delivery: ['Delivery', 'CD2', 'Deliver IL-2 to CD2-bearing immune cells', 'Antibody-decorated nanoparticles carry IL-2 to T cells and NK cells. The intended formulation uses PLGA particles and a humanized anti-CD2 antibody.', 'Antibody qualification and reproducible formulation are part of the proposed development work.'],
    support: ['Cellular support', 'Treg', 'Engage the cells that support regulation', 'Specialized NK cells provide local TGF-β that supports induced Tregs. Because the particles carry IL-2 only, that TGF-β comes from the patient’s own cells rather than from an administered dose of a cytokine whose toxicity has limited its use.', 'Published preclinical evidence supports the mechanism. Durable benefit in patients has not been established.'],
    specificity: ['Disease direction', 'SLE', 'Pair regulation with lupus-associated peptides', 'Separate histone peptide-loaded nanoparticles are proposed to direct the regulatory response toward lupus-associated antigens.', 'Lupus antigen specificity and the performance of the dual-nanoparticle combination remain to be established.']
  };
  var stageButtons = document.querySelectorAll('[data-stage]');
  stageButtons.forEach(function (button) {
    button.addEventListener('click', function () {
      var values = stages[button.dataset.stage];
      ['mechanism-label', 'mechanism-cell', 'mechanism-title', 'mechanism-copy', 'mechanism-boundary'].forEach(function (id, i) { document.getElementById(id).textContent = values[i]; });
      stageButtons.forEach(function (item) { item.setAttribute('aria-pressed', String(item === button)); });
    });
  });

  // Progressive enhancement: the complete bibliography remains visible without JavaScript.
  var publicationTools = document.querySelector('.publication-tools');
  if (publicationTools) {
    publicationTools.hidden = false;
    var filters = publicationTools.querySelectorAll('[data-publication-filter]');
    var papers = document.querySelectorAll('[data-publication-type]');
    filters.forEach(function (button) {
      button.addEventListener('click', function () {
        var selected = button.dataset.publicationFilter, count = 0;
        papers.forEach(function (paper) {
          paper.hidden = selected !== 'all' && paper.dataset.publicationType !== selected;
          if (!paper.hidden) count++;
        });
        filters.forEach(function (filter) { filter.setAttribute('aria-pressed', String(filter === button)); });
        document.getElementById('publication-status').textContent = selected === 'all'
          ? 'Showing all ' + count + ' publications'
          : 'Showing ' + count + (selected === 'study' ? ' original research studies' : ' perspective article');
      });
    });
  }

  var copy = document.getElementById('copy-email');
  if (copy) copy.addEventListener('click', function () {
    function fallback() {
      var range = document.createRange(); range.selectNodeContents(document.getElementById('email-text'));
      var selection = window.getSelection(); selection.removeAllRanges(); selection.addRange(range); copy.textContent = 'Email selected';
    }
    if (!navigator.clipboard) { fallback(); return; }
    navigator.clipboard.writeText(EMAIL).then(function () { copy.textContent = 'Copied'; setTimeout(function () { copy.textContent = 'Copy'; }, 1800); }, fallback);
  });
  var form = document.getElementById('contact-form'), status = document.getElementById('form-status');
  if (form) {
    var requestedTopic = new URLSearchParams(location.search).get('topic');
    if (['research', 'partner', 'investor', 'general'].includes(requestedTopic)) form.elements.topic.value = requestedTopic;
    form.addEventListener('submit', function (event) {
      event.preventDefault();
      var fields = form.elements;
      var missing = ['first-name', 'last-name', 'email', 'message'].filter(function (id) { return !document.getElementById(id).value.trim(); });
      if (missing.length) { status.textContent = 'Please complete every required field.'; document.getElementById(missing[0]).focus(); return; }
      if (!fields.email.checkValidity()) { status.textContent = 'Please enter a valid email address.'; fields.email.focus(); return; }
      var name = fields.firstName.value.trim() + ' ' + fields.lastName.value.trim();
      var subject = fields.topic.options[fields.topic.selectedIndex].text + ' from ' + name;
      var body = fields.message.value.trim() + '\n\n' + name + '\n' + fields.email.value.trim();
      status.textContent = 'Your mail application should open with a draft. You still need to send it. If it does not open, email ' + EMAIL + ' directly.';
      location.href = 'mailto:' + EMAIL + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
    });
  }
})();
