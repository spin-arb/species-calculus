(() => {
  // An inline formula that cannot fit its line even when broken scrolls within its own box,
  // so the page never scrolls sideways on a phone.
  function fit() {
    document.querySelectorAll('span.arithmatex').forEach(el => {
      el.classList.remove('wide');
      const box = el.closest('p, li, dd, td, div');
      if (!box) return;
      const right = box.getBoundingClientRect().right;
      if ([...el.getClientRects()].some(r => r.right > right + 1)) el.classList.add('wide');
    });
  }
  function render() {
    document.querySelectorAll('.arithmatex').forEach(el => {
      if (el.dataset.rendered) return;
      const source = el.textContent.trim();
      katex.render(source.slice(2, -2), el, {
        displayMode: source.startsWith('\\['), throwOnError: false,
        trust: false, output: 'htmlAndMathml'
      });
      el.dataset.rendered = 'true';
    });
    fit();
  }
  let pending;
  addEventListener('resize', () => { clearTimeout(pending); pending = setTimeout(fit, 150); });
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', render);
  else render();
})();
