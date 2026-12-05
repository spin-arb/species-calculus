(() => {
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
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', render);
  else render();
})();
