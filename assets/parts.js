/* parts finder (webshop page) and four-product teaser (home) */
(() => {
  const { $, $$, WA, esc } = window.WC;
  const P = (window.WC_PRODUCTS || []).filter(p => p.n);
  const eur = n => '€' + (Number.isInteger(n) ? n : n.toFixed(2).replace('.', ','));
  const card = p => `<a class="part" href="${p.u}" target="_blank" rel="noopener">
          <div class="im">${p.i ? `<img src="${p.i}" alt="${esc(p.n)}" loading="lazy">` : `<div class="none">${p.m || 'BMW'}</div>`}</div>
          <div class="bd"><span class="cat">${p.m ? p.m + ', ' : ''}${esc(p.c.toLowerCase())}</span><h4>${esc(p.n)}</h4>
          <div class="row"><b>${eur(p.p)}</b><span class="${p.s ? '' : 'out'}">${p.s ? 'Op voorraad' : 'Uitverkocht'}</span></div></div></a>`;

  // mix categories so the first screen isn't twelve trim strips in a row
  const mix = list => {
    const buckets = new Map();
    list.forEach(p => { if (!buckets.has(p.c)) buckets.set(p.c, []); buckets.get(p.c).push(p); });
    const out = [], qs = [...buckets.values()];
    while (out.length < list.length) qs.forEach(b => b.length && out.push(b.shift()));
    return out;
  };

  const teaser = $('#teaserGrid');
  if (teaser) teaser.innerHTML = mix(P.filter(p => p.s && p.i)).slice(0, 4).map(card).join('');

  if (!$('#tabs')) return;
  const MODELS = [['Alle', 'Alle'], ['E30', 'E30'], ['E36', 'E36'], ['E39', 'E39'], ['E46', 'E46'], ['E9x', 'E87 / E90']];
  let model = 'Alle', cat = '', q = '', shown = 12;
  const count = m => m === 'Alle' ? P.length : P.filter(p => p.m === m).length;
  $('#tabs').innerHTML = MODELS.filter(([m]) => count(m)).map(([m, label]) => `<button class="tab" role="tab" aria-selected="${m === model}" data-m="${m}">${label}<sup>${count(m)}</sup></button>`).join('');
  $('#cat').innerHTML = '<option value="">Alle categorieën</option>' + [...new Set(P.map(p => p.c))].sort((a, b) => a.localeCompare(b, 'nl')).map(c => `<option>${esc(c)}</option>`).join('');

  const render = () => {
    const terms = q.toLowerCase().split(/\s+/).filter(Boolean);
    let list = P.filter(p => (model === 'Alle' || p.m === model) && (!cat || p.c === cat) && terms.every(t => `${p.n} ${p.c} ${p.m || ''}`.toLowerCase().includes(t)));
    list.sort((a, b) => (b.s - a.s) || (!!b.i - !!a.i));
    if (!terms.length && !cat) { const ok = list.filter(p => p.s && p.i), rest = list.filter(p => !(p.s && p.i)); list = [...mix(ok), ...rest]; }
    $('#grid').innerHTML = list.length
      ? list.slice(0, shown).map(card).join('')
      : `<div class="nothing">Niets gevonden voor "${esc(q)}". <a href="${WA + encodeURIComponent('Hoi Wickedcars, hebben jullie dit nog liggen: ' + q)}" target="_blank" rel="noopener">Vraag het via WhatsApp</a>.</div>`;
    $('#info').textContent = list.length ? `${Math.min(shown, list.length)} van ${list.length} onderdelen` : '';
    $('#more').hidden = list.length <= shown;
  };
  $('#tabs').addEventListener('click', e => { const b = e.target.closest('.tab'); if (!b) return; model = b.dataset.m; shown = 12; $$('.tab').forEach(t => t.setAttribute('aria-selected', t === b)); render(); });
  $('#cat').addEventListener('change', e => { cat = e.target.value; shown = 12; render(); });
  let tm; $('#q').addEventListener('input', e => { clearTimeout(tm); tm = setTimeout(() => { q = e.target.value.trim(); shown = 12; render(); }, 120); });
  $('#more').addEventListener('click', () => { shown += 12; render(); });
  render();
})();
