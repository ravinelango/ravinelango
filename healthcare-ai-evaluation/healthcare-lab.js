(() => {
  'use strict';
  const root = document.querySelector('#lab');
  if (!root) return;
  const query = name => root.querySelector(name);
  const all = (el, s) => Array.from(el.querySelectorAll(s));
  const tabs = all(root, '.lab-tab');
  const scenarios = all(root, '.lab-case').map((section, i) => {
    const items = all(section, '.lab-example').map(row => {
      const [key, value, field, variant] = all(row, 'dt,dd').map(n => n.textContent);
      return {
        id: row.dataset.id, key, value, field, variant,
        claim: row.querySelector('blockquote').textContent,
        expected: row.querySelector('strong').textContent,
        why: row.querySelector('details span').textContent
      };
    });
    return { slug: section.id, name: tabs[i].querySelector('span').textContent, items };
  });
  if (!scenarios.length || scenarios.some(s => s.items.length !== 3)) return;
  const total = scenarios.reduce((sum, s) => sum + s.items.length, 0);
  const choices = all(root, '[data-verdict]');
  const options = all(root, '[data-variant]');
  const answers = new Map();
  const thread = query('.lab-readout');
  const title = query('#lab-title');
  const response = query('.lab-response');
  const next = query('.lab-next');
  const reset = query('.lab-reset');
  const progress = query('progress');
  const completion = query('.lab-complete');
  let i = 0, j = 0;
  const current = () => scenarios[i].items[j];
  const getHash = () => scenarios.findIndex(s => '#'+s.slug === location.hash);
  const count = () => Array.from(answers.values()).filter(a => a.correct).length;

  function score() {
    const item = current(), ans = answers.get(item.id);
    choices.forEach(b => {
      const picked = ans?.pick === b.dataset.verdict;
      b.setAttribute('aria-pressed', String(picked));
      b.setAttribute('aria-disabled', String(Boolean(ans)));
      b.classList.toggle('match', Boolean(ans) && b.dataset.verdict === item.expected);
      b.classList.toggle('missed', picked && !ans.correct);
    });
    response.hidden = !ans;
    if (ans) {
      response.dataset.correct = String(ans.correct);
      query('.lab-result').textContent = ans.correct ? 'Correct · ' + item.expected : 'Reference verdict · ' + item.expected;
      query('.lab-why').textContent = item.why;
    }
    const done = answers.size === total;
    next.hidden = !ans || done;
    reset.hidden = !answers.size;
    query('.lab-tally').textContent = answers.size + ' of ' + total + ' reviewed' +
      (answers.size ? ' · ' + count() + ' correct' : '');
    progress.value = answers.size;
    scenarios.forEach((s,k) => {
      const reviewed = s.items.filter(x => answers.has(x.id)).length;
      tabs[k].querySelector('small').textContent = reviewed + '/' + s.items.length;
      tabs[k].setAttribute('aria-label', s.name + ', ' + reviewed + ' of ' + s.items.length + ' reviewed');
    });
    completion.hidden = !done;
    if (done) {
      query('.lab-final').textContent = count() + ' of ' + total + ' correct on the first try.';
      const misses = Array.from(answers.entries()).filter(([,a]) => !a.correct);
      query('.lab-review').textContent = misses.length ? 'Review missed tests' : 'All verdicts matched the reference labels.';
      const list = query('.lab-misses');
      list.replaceChildren();
      for (const [id, a] of misses) {
        const b = document.createElement('button');
        b.type = 'button';
        b.textContent = id;
        b.setAttribute('aria-label', 'Review ' + id + ', ' + scenarios[a.i].name);
        b.addEventListener('click', () => show(a.i, a.j, true));
        list.append(b);
      }
    }
  }

  function show(topic, version, focus = false) {
    i = topic; j = version;
    const s = scenarios[i], item = current();
    tabs.forEach((tab,k) => {
      if (k===i) tab.setAttribute('aria-current','true');
      else tab.removeAttribute('aria-current');
    });
    title.textContent = s.name;
    query('.lab-id').textContent = item.id;
    query('.lab-fixed-key').textContent = item.key;
    query('.lab-fixed-value').textContent = item.value;
    query('.lab-variable').textContent = item.field;
    query('.lab-claim').textContent = '“' + item.claim + '”';
    options.forEach((b,k) => {
      b.textContent = s.items[k].variant;
      b.setAttribute('aria-pressed', String(k===j));
      b.title = s.items[k].id;
    });
    score();
    if (focus) {
      history.replaceState(null,'','#'+s.slug);
      title.focus({preventScroll:true});
      const y = thread.getBoundingClientRect().top;
      if (matchMedia('(max-width: 52rem)').matches || y < document.querySelector('.mast').offsetHeight) {
        thread.scrollIntoView({block:'start',behavior:'instant'});
      }
    }
  }

  const untried = k => scenarios[k].items.findIndex(t => !answers.has(t.id));
  tabs.forEach((tab,k) => tab.addEventListener('click', e => {
    if (e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return;
    e.preventDefault();
    show(k, Math.max(0,untried(k)), true);
  }));
  options.forEach((b,k) => b.addEventListener('click', () => show(i,k)));
  choices.forEach(b => b.addEventListener('click', () => {
    const item = current();
    if (answers.has(item.id)) return;
    const pick = b.dataset.verdict;
    answers.set(item.id,{ i, j, pick, correct:pick===item.expected });
    score();
    // Keep the explanation and the next action together on short screens.
    const mastHeight = document.querySelector('.mast').offsetHeight;
    const area = query('.lab-progress');
    const bottom = area.getBoundingClientRect().bottom;
    if (bottom > window.innerHeight - 12) {
      if (bottom - response.getBoundingClientRect().top + mastHeight + 24 > window.innerHeight) {
        response.scrollIntoView({block:'start',behavior:'instant'});
      } else {
        area.scrollIntoView({block:'end',behavior:'instant'});
      }
    }
  }));
  next.addEventListener('click', () => {
    for (let jump=1; jump<=scenarios.length; jump++) {
      const k = (i+jump)%scenarios.length;
      const v = untried(k);
      if (v>=0) { show(k,v,true); break; }
    }
  });
  reset.addEventListener('click', () => {
    answers.clear();
    show(0,0,true);
  });
  function follow() {
    const k = getHash();
    if (k<0) return;
    show(k,0);
    thread.scrollIntoView({block:'start',behavior:'instant'});
  }
  window.addEventListener('hashchange',follow);
  show(Math.max(getHash(),0),0);
  query('.lab-records').hidden = true;
  thread.hidden = false;
  query('.lab-progress').hidden = false;
  root.classList.add('is-ready');
  if (getHash()>=0) follow();
})();
