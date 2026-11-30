(() => {
  const key = 'parva-theme';
  const root = document.documentElement;
  const themeColor = document.querySelector('meta[name="theme-color"]');

  function applyTheme(theme) {
    root.dataset.theme = theme;
    themeColor.content = theme === 'light' ? '#faf9f5' : '#191a16';
  }

  try {
    if (localStorage.getItem(key) === 'light') applyTheme('light');
  } catch {
    // Use the document default when browser storage is unavailable.
  }

  document.addEventListener('DOMContentLoaded', () => {
    const toggle = document.querySelector('.theme-toggle');
    const label = toggle.querySelector('.theme-label');

    function updateLabel() {
      label.textContent = root.dataset.theme === 'light'
        ? toggle.dataset.darkLabel
        : toggle.dataset.lightLabel;
      toggle.setAttribute('aria-label', label.textContent);
    }

    updateLabel();
    toggle.hidden = false;
    toggle.addEventListener('click', () => {
      applyTheme(root.dataset.theme === 'dark' ? 'light' : 'dark');
      updateLabel();
      try {
        localStorage.setItem(key, root.dataset.theme);
      } catch {
        // The current page still uses the selected theme.
      }
    });
  }, { once: true });
})();
