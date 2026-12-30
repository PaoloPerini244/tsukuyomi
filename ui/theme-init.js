// Día y noche. Se carga en el <head>, antes de dibujar, para que la página no parpadee en blanco al abrir de noche.
(() => {
  const KEY = 'tsukuyomi-theme', root = document.documentElement, system = matchMedia('(prefers-color-scheme: dark)');
  const saved = () => { try { return localStorage.getItem(KEY); } catch { return null; } };
  const apply = () => {
    const mode = ['light', 'dark'].includes(saved()) ? saved() : system.matches ? 'dark' : 'light';
    root.dataset.theme = root.style.colorScheme = mode;
    document.querySelector('meta[name="theme-color"]')?.setAttribute('content', mode === 'dark' ? '#202020' : '#f7f7f5');
    document.querySelector('#theme-btn')?.setAttribute('aria-pressed', String(mode === 'dark'));
  };
  apply();
  system.addEventListener('change', apply);  // sin elección guardada, sigue al sistema
  addEventListener('DOMContentLoaded', () => {
    apply();
    document.querySelector('#theme-btn').onclick = () => {
      try { localStorage.setItem(KEY, root.dataset.theme === 'dark' ? 'light' : 'dark'); } catch { return; }
      apply();
    };
  });
})();
