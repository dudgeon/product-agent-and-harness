(function () {
  var root = document.querySelector('.wrap');
  var buttons = Array.prototype.slice.call(document.querySelectorAll('.fb'));
  var acts = Array.prototype.slice.call(document.querySelectorAll('.act'));
  var marks = Array.prototype.slice.call(document.querySelectorAll('.staff .nt'));
  var active = null;
  function apply() {
    root.classList.toggle('dim', active !== null);
    buttons.forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.band === active)); });
    acts.forEach(function (a) { a.classList.toggle('off', active !== null && a.dataset.band !== active); });
    marks.forEach(function (m) { m.classList.toggle('off', active !== null && !m.classList.contains('b' + active)); });
  }
  buttons.forEach(function (b) {
    b.addEventListener('click', function () { active = active === b.dataset.band ? null : b.dataset.band; apply(); });
  });
  var all = document.getElementById('toggle-all');
  all.addEventListener('click', function () {
    var open = all.getAttribute('aria-pressed') !== 'true';
    document.querySelectorAll('.act details').forEach(function (d) { d.open = open; });
    all.setAttribute('aria-pressed', String(open));
    all.textContent = open ? 'Close all details' : 'Open all details';
  });
  function openTarget() {
    var el = location.hash && document.getElementById(location.hash.slice(1));
    if (el && el.classList.contains('act')) { el.classList.remove('off'); }
  }
  window.addEventListener('hashchange', openTarget);
  openTarget();
})();
