/* shared: nav, mobile menu, reveal, hero video */
(() => {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  window.WC = {
    $, $$,
    WA: 'https://wa.me/31352031033?text=',
    esc: s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]))
  };

  // hero video: portrait cut on phones, landscape elsewhere; stays a still image for reduced motion
  const hv = $('#heroVideo');
  if (hv && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    const portrait = matchMedia('(max-width: 760px) and (orientation: portrait)').matches;
    if (portrait) hv.src = hv.dataset.portrait;
    else { hv.innerHTML = `<source src="${hv.dataset.webm}" type="video/webm"><source src="${hv.dataset.mp4}" type="video/mp4">`; hv.load(); }
    hv.play().catch(() => {});
  }

  // nav turns solid once the hero copy scrolls under it; inner pages are always solid
  const nav = $('#nav'), heroIn = $('.hero-in');
  if (heroIn) new IntersectionObserver(([e]) => nav.classList.toggle('solid', !e.isIntersecting), { rootMargin: '-80px 0px 0px 0px' }).observe(heroIn);
  else nav.classList.add('solid');

  // mobile menu
  const burger = $('#burger'), menu = $('#menu');
  const setMenu = open => { menu.classList.toggle('open', open); burger.setAttribute('aria-expanded', open); burger.textContent = open ? 'Sluiten' : 'Menu'; document.body.style.overflow = open ? 'hidden' : ''; };
  burger.addEventListener('click', () => setMenu(!menu.classList.contains('open')));
  $$('a', menu).forEach(a => a.addEventListener('click', () => setMenu(false)));
  addEventListener('keydown', e => e.key === 'Escape' && setMenu(false));
  matchMedia('(min-width: 1181px)').addEventListener('change', e => e.matches && setMenu(false));

  // reveal on scroll
  const rv = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); rv.unobserve(e.target); } }), { rootMargin: '0px 0px -8% 0px' });
  $$('.rv').forEach(el => rv.observe(el));
})();
