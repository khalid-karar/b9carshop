// Reflection board: straight light lines bend where the panel is dented.
(function () {
  var svg = document.getElementById('board'), range = document.getElementById('pull');
  if (!svg || !range) return;
  var out = document.getElementById('state'), NS = 'http://www.w3.org/2000/svg', lines = [];
  for (var i = 0; i < 17; i++) {
    var p = document.createElementNS(NS, 'path');
    p.setAttribute('fill', 'none'); p.setAttribute('stroke', i % 2 ? '#f0dca0' : '#c9a45c');
    p.setAttribute('stroke-width', '7'); svg.appendChild(p); lines.push(p);
  }
  function draw() {
    var depth = 1 - range.value / 100;
    lines.forEach(function (p, i) {
      var y0 = 12 + i * 25.5, d = '';
      for (var x = 0; x <= 600; x += 8) {
        var dx = x - 310, dy = y0 - 215, g = Math.exp(-(dx * dx) / 11000 - (dy * dy) / 7000);
        var y = y0 - depth * 52 * g * (dy / 75);
        d += (x ? 'L' : 'M') + x + ' ' + y.toFixed(1);
      }
      p.setAttribute('d', d);
    });
    out.textContent = range.value > 96 ? out.dataset.done : out.dataset.start;
  }
  range.addEventListener('input', draw); draw();
})();
// Videos load only when pressed.
document.querySelectorAll('.video button').forEach(function (b) {
  b.addEventListener('click', function () {
    var f = document.createElement('iframe');
    f.src = b.dataset.src; f.title = b.getAttribute('aria-label');
    f.allow = 'autoplay; encrypted-media; picture-in-picture'; f.allowFullscreen = true;
    b.replaceWith(f);
  });
});
// Damage form opens WhatsApp with the message written. Nothing is stored.
var form = document.getElementById('quote');
if (form) form.addEventListener('submit', function (e) {
  e.preventDefault();
  var lines = [form.dataset.hello];
  form.querySelectorAll('[data-label]').forEach(function (el) {
    if (el.value.trim()) lines.push(el.dataset.label + ': ' + el.value.trim());
  });
  window.open('https://wa.me/966590205155?text=' + encodeURIComponent(lines.join('\n')), '_blank', 'noopener');
});
