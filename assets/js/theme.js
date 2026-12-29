// Dark mode. Follows the system setting until the visitor uses the switch; that choice is then
// remembered in this browser. The layout applies the same rule before each page is drawn.
(function () {
  const root = document.documentElement;
  const button = document.querySelector('.theme-switch');
  const system = matchMedia('(prefers-color-scheme: dark)');
  let choice = null; // 'light' or 'dark' once the switch has been used

  function show() {
    const dark = choice ? choice === 'dark' : system.matches;
    if (dark) root.dataset.theme = 'dark'; else delete root.dataset.theme;
    button.setAttribute('aria-checked', String(dark));
  }
  function load() {
    try { choice = localStorage.getItem('theme'); } catch (e) {}
    show();
  }

  button.addEventListener('click', () => {
    choice = root.dataset.theme === 'dark' ? 'light' : 'dark';
    show();
    try { localStorage.setItem('theme', choice); } catch (e) {}
  });
  system.addEventListener('change', show);
  addEventListener('storage', load);                                   // switched in another tab
  addEventListener('pageshow', e => { if (e.persisted) load(); });     // restored by the Back button
  load();
})();
