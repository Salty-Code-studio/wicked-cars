/* training dates and event agenda; past dates expire on their own */
(() => {
  const { $, WA } = window.WC;
  const today = new Date(); today.setHours(0, 0, 0, 0);
  const D = s => new Date(s + 'T00:00:00');
  const M = ['jan', 'feb', 'mrt', 'apr', 'mei', 'jun', 'jul', 'aug', 'sep', 'okt', 'nov', 'dec'];
  const W = ['zondag', 'maandag', 'dinsdag', 'woensdag', 'donderdag', 'vrijdag', 'zaterdag'];
  const IG = 'https://www.instagram.com/wickedcars_nl/';

  const slots = $('#slots');
  if (slots) {
    const TRAININGS = ['2026-03-26', '2026-04-16'];
    const nextT = TRAININGS.map(D).filter(d => d >= today);
    if (!nextT.length) { $('#bookBtn').remove(); $('#bookHint').remove(); }
    slots.innerHTML = nextT.length
      ? nextT.map(d => `<div class="slot"><b>${W[d.getDay()]} ${d.getDate()} ${M[d.getMonth()]}</b><a href="${WA + encodeURIComponent('Hoi, ik wil meedoen aan de drifttraining op ' + d.toLocaleDateString('nl-NL'))}" target="_blank" rel="noopener">Reserveer</a></div>`).join('')
      : `<div class="waitlist"><p>De volgende training staat nog niet gepland. Wil je mee? Zet je naam alvast op de lijst.</p><a class="btn btn-l" href="${WA + encodeURIComponent('Hoi Wickedcars, zet me op de lijst voor de volgende drifttraining.')}" target="_blank" rel="noopener">Zet me op de lijst</a></div>`;
  }

  const board = $('#board');
  if (board) {
    const EVENTS = [
      { from: '2026-02-15', title: 'Drifticated', where: 'Midland Circuit, Lelystad', kind: 'Driftdag' },
      { from: '2026-02-18', title: 'Dutch Drift League', where: 'Midland Circuit, Lelystad', kind: 'Driftdag' },
      { from: '2026-04-25', to: '2026-04-26', title: 'NDC Nürburgring Drift Cup', where: 'Nürburgring, Duitsland', kind: 'Demo en wedstrijd' },
      { from: '2026-09-05', to: '2026-09-06', title: 'NDC Nürburgring Drift Cup', where: 'Nürburgring, Duitsland', kind: 'Demo en wedstrijd' },
      { from: '2026-10-25', to: '2026-10-26', title: 'NDC Nürburgring Drift Cup', where: 'Nürburgring, Duitsland', kind: 'Demo en wedstrijd' }
    ];
    const upcoming = EVENTS.filter(e => D(e.to || e.from) >= today).sort((a, b) => D(a.from) - D(b.from));
    const when = e => { const a = D(e.from), b = e.to && D(e.to); return b ? `${a.getDate()} en ${b.getDate()} ${M[b.getMonth()]}` : `${a.getDate()} ${M[a.getMonth()]}`; };
    const until = e => { const n = Math.round((D(e.from) - today) / 864e5); return n <= 0 ? 'Dit weekend' : n === 1 ? 'Morgen' : n <= 45 ? `Over ${n} dagen` : e.kind; };
    if (upcoming.length) board.innerHTML = upcoming.map(e => `<div class="race"><div class="d">${when(e)}</div><div><h4>${e.title}</h4><p>${e.where}</p></div><span class="tag">${until(e)}</span></div>`).join('');
    else {
      board.classList.add('is-empty');
      board.innerHTML = `<div class="empty"><div class="ph wm"><img src="${board.dataset.img}" alt="BMW met oranje streep in een bocht op nat asfalt" loading="lazy"></div><div class="tx"><h3>De nieuwe data staan nog niet vast.</h3><p>Zodra er een event of driftdag is, staat het hier. App ons, dan hoor je het als eerste.</p><div class="links"><a class="btn btn-o" href="${WA + encodeURIComponent('Hoi Wickedcars, laat je het weten als er nieuwe events of driftdagen zijn?')}" target="_blank" rel="noopener">Hou me op de hoogte</a><a class="more" href="${IG}" target="_blank" rel="noopener">Volg @wickedcars_nl</a></div></div></div>`;
    }
  }
})();
