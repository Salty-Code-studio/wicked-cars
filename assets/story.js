/* drift story: one sentinel per step, no scroll listeners */
(() => {
  const { $$ } = window.WC;
  const steps = $$('.step'), frames = $$('.frame');
  const show = i => { steps.forEach((s, k) => s.classList.toggle('on', k === i)); frames.forEach((f, k) => f.classList.toggle('on', k === i)); };
  const st = new IntersectionObserver(es => es.forEach(e => e.isIntersecting && show(+e.target.dataset.i)), { rootMargin: '-50% 0px -50% 0px' });
  $$('.sentinels div').forEach(s => st.observe(s));
})();
