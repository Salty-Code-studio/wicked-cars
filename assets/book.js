/* booking form -> WhatsApp */
(() => {
  const { $, WA } = window.WC;
  $('#bookForm').addEventListener('submit', e => {
    e.preventDefault();
    const f = new FormData(e.target), v = k => (f.get(k) || '').trim();
    const msg = ['Hoi Wickedcars, ik wil graag een afspraak maken.', '', 'Werk: ' + v('job')];
    if (v('plate')) msg.push('Kenteken: ' + v('plate').toUpperCase());
    if (v('car')) msg.push('Auto: ' + v('car'));
    if (v('note')) msg.push(v('note'));
    open(WA + encodeURIComponent(msg.join('\n')), '_blank', 'noopener');
  });
})();
