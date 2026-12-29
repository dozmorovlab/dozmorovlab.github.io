// Search and filter the publication list. Without JavaScript the full list is shown.
(function () {
  const form = document.getElementById('filters');
  const box = document.getElementById('q');
  const count = document.getElementById('count');
  const buttons = [...form.querySelectorAll('button')];
  const years = [...document.querySelectorAll('.year')];
  const fold = s => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
  const pubs = [...document.querySelectorAll('.pub')].map(el => ({
    el, type: el.dataset.type, preprint: 'preprint' in el.dataset, text: fold(el.textContent)
  }));
  let show = 'all';

  const inGroup = p =>
    show === 'all' ? true :
    show === 'preprint' ? p.preprint :
    show === 'lead' ? p.type === 'lead' || p.type === 'equal' :
    p.type === show;

  function update() {
    const words = fold(box.value).split(/\s+/).filter(Boolean);
    let n = 0;
    for (const p of pubs) {
      const ok = inGroup(p) && words.every(w => p.text.includes(w));
      p.el.hidden = !ok;
      if (ok) n++;
    }
    for (const y of years) y.hidden = !y.querySelector('.pub:not([hidden])');
    for (const b of buttons) b.setAttribute('aria-pressed', String(b.dataset.show === show));
    count.textContent = n === 0
      ? 'No publications match. Try fewer words or another filter.'
      : n === pubs.length ? `${n} publications` : `${n} of ${pubs.length} publications`;
  }

  form.addEventListener('submit', e => e.preventDefault());
  box.addEventListener('input', update);
  for (const b of buttons) b.addEventListener('click', () => { show = b.dataset.show; update(); });
  form.hidden = false;
  update();
})();
