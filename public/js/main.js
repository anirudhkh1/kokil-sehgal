/* Kokil Sehgal: small enhancements. Every page reads fine without this file. */
(function () {
  'use strict';

  var EMAIL = 'hello@kokilsehgal.com';
  var calm = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  /* ---- Carton: folds the flat print net into a box -------------------------
     fold runs from 0 (flat sheet) to 1 (closed box). Each panel turns on its own
     hinge during its own part of that range, in the order you would fold it. */
  var stage = $('.carton__stage');
  if (stage) {
    var net = $('.net', stage);
    var shadow = $('.carton__shadow', stage);
    var button = $('.carton__fold');
    // selector, axis, closed angle, start, end
    var hinges = [
      ['.p-left', 'Y', -90, 0, 0.45], ['.p-right', 'Y', 90, 0, 0.45],
      ['.p-glue', 'Y', 94, 0.1, 0.4], ['.p-back', 'Y', 90, 0.15, 0.6],
      ['.p-dust--t', 'X', 94, 0.4, 0.65], ['.p-dust--b', 'X', -94, 0.4, 0.65],
      ['.p-ttuck', 'X', 94, 0.45, 0.8], ['.p-btuck', 'X', -94, 0.45, 0.8],
      ['.p-top', 'X', 90, 0.6, 1], ['.p-bottom', 'X', -90, 0.6, 1]
    ].map(function (h) { return { els: $$(h[0], net), axis: h[1], to: h[2], a: h[3], b: h[4] }; });

    var fold = 0, rx = 0, ry = 0, frame = 0;
    var CLOSED = { rx: -20, ry: -33 };
    var ease = function (x) { x = Math.max(0, Math.min(1, x)); return x * x * (3 - 2 * x); };

    var draw = function () {
      hinges.forEach(function (h) {
        var deg = h.to * ease((fold - h.a) / (h.b - h.a));
        h.els.forEach(function (el) { el.style.transform = deg ? 'rotate' + h.axis + '(' + deg.toFixed(2) + 'deg)' : 'none'; });
      });
      // Flaps that end up inside the closed box are not drawn at all.
      net.classList.toggle('is-closed', fold > 0.995);
      var w = stage.clientWidth, t = ease(fold), grow = ease((fold - 0.45) / 0.55);
      var flat = Math.min(w / 1090, stage.clientHeight / 850);
      var box = Math.min(w / 540, stage.clientHeight / 560);
      var k = flat + (box - flat) * grow;
      // Flat: centre the whole sheet. Closed: turn around the middle of the box.
      net.style.transform = 'scale3d(' + k + ',' + k + ',' + k + ') rotateX(' + rx + 'deg) rotateY(' + ry + 'deg) translate3d(' + (-212 * (1 - t)) + 'px,0,' + (71 * t) + 'px)';
      net.style.setProperty('--fold', t.toFixed(3));
      shadow.style.opacity = 0.55 * t;
    };

    var play = function (to) {
      cancelAnimationFrame(frame);
      button.textContent = to ? 'Unfold the box' : 'Fold it up';
      var from = { f: fold, rx: rx, ry: ry }, end = to ? CLOSED : { rx: 0, ry: 0 };
      if (calm) { fold = to; rx = end.rx; ry = end.ry; draw(); return; }
      var start = 0, time = 1900;
      var step = function (now) {
        start = start || now;
        var p = Math.min(1, (now - start) / time), e = ease(p);
        fold = from.f + (to - from.f) * p;
        rx = from.rx + (end.rx - from.rx) * e;
        ry = from.ry + (end.ry - from.ry) * e;
        draw();
        if (p < 1) frame = requestAnimationFrame(step);
      };
      frame = requestAnimationFrame(step);
    };

    var target = 1;
    button.hidden = false;
    button.addEventListener('click', function () { target = target ? 0 : 1; play(target); });

    var drag = null;
    stage.addEventListener('pointerdown', function (e) {
      if (!target) return;
      cancelAnimationFrame(frame); if (fold < 1) { fold = 1; }
      drag = { x: e.clientX, y: e.clientY, rx: rx, ry: ry };
      stage.setPointerCapture(e.pointerId);
    });
    stage.addEventListener('pointermove', function (e) {
      if (!drag) return;
      ry = drag.ry + (e.clientX - drag.x) * 0.5;
      rx = Math.max(-70, Math.min(70, drag.rx - (e.clientY - drag.y) * 0.4));
      draw();
    });
    ['pointerup', 'pointercancel'].forEach(function (n) { stage.addEventListener(n, function () { drag = null; }); });
    // Same control for keyboards: focus the box and use the arrow keys.
    stage.addEventListener('keydown', function (e) {
      var d = { ArrowLeft: [0, -15], ArrowRight: [0, 15], ArrowUp: [15, 0], ArrowDown: [-15, 0] }[e.key];
      if (!d || !target) return;
      e.preventDefault();
      rx = Math.max(-70, Math.min(70, rx + d[0])); ry += d[1]; draw();
    });

    $$('.carton__flavours input').forEach(function (input) {
      input.addEventListener('change', function () {
        var url = '/images/carton-' + input.value + '.webp', img = new Image();
        img.onload = function () { net.style.setProperty('--art', 'url(' + url + ')'); };
        img.src = url;
      });
    });

    window.addEventListener('resize', draw);
    draw();
    if (calm) play(1); else setTimeout(function () { if (target && fold === 0) play(1); }, 900);
  }

  /* ---- Looping clips play only while on screen ----------------------------- */
  var loops = $$('video.loop');
  if (calm || !('IntersectionObserver' in window)) {
    // Leave the poster frame. The viewer still offers normal video controls.
  } else {
    var seen = new IntersectionObserver(function (list) {
      list.forEach(function (x) {
        if (x.isIntersecting) { var p = x.target.play(); if (p) p.catch(function () {}); } else { x.target.pause(); }
      });
    }, { rootMargin: '100px' });
    loops.forEach(function (v) { seen.observe(v); });
  }

  /* ---- Full-size viewer on project pages ----------------------------------- */
  var shots = $$('a[data-zoom]');
  if (shots.length && window.HTMLDialogElement) {
    var box = document.createElement('dialog');
    box.className = 'viewer';
    box.setAttribute('aria-label', 'Full-size artwork');
    box.innerHTML = '<button class="viewer__close" type="button">Close</button><div class="viewer__scroll"></div>' +
      '<button class="viewer__prev" type="button">Previous</button><button class="viewer__next" type="button">Next</button>';
    document.body.appendChild(box);
    var area = $('.viewer__scroll', box), at = 0;
    var show = function (i) {
      at = (i + shots.length) % shots.length;
      var a = shots[at], media = a.firstElementChild, el;
      if (media.tagName === 'VIDEO') {
        el = document.createElement('video');
        el.src = a.href; el.controls = true; el.loop = true; el.muted = true; el.autoplay = !calm; el.playsInline = true;
        el.setAttribute('aria-label', media.getAttribute('aria-label'));
      } else {
        el = new Image(); el.src = a.href; el.alt = media.alt;
      }
      el.className = a.classList.contains('shot--tall') ? 'long' : 'fit';
      area.replaceChildren(el);
      area.scrollTop = 0;
    };
    shots.forEach(function (a, i) {
      a.addEventListener('click', function (e) {
        if (e.metaKey || e.ctrlKey || e.shiftKey) return;
        e.preventDefault(); show(i); box.showModal(); document.documentElement.style.overflow = 'hidden';
      });
    });
    box.addEventListener('close', function () { area.replaceChildren(); document.documentElement.style.overflow = ''; shots[at].focus(); });
    $('.viewer__close', box).addEventListener('click', function () { box.close(); });
    $('.viewer__prev', box).addEventListener('click', function () { show(at - 1); });
    $('.viewer__next', box).addEventListener('click', function () { show(at + 1); });
    area.addEventListener('click', function (e) { if (e.target === area) box.close(); });
    box.addEventListener('keydown', function (e) {
      if (e.target.tagName === 'VIDEO') return;
      if (e.key === 'ArrowLeft') show(at - 1);
      if (e.key === 'ArrowRight') show(at + 1);
    });
  }

  /* ---- Contact form: opens the visitor's email app with the message filled in */
  var form = $('#contact-form');
  if (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!form.reportValidity()) return;
      var f = new FormData(form);
      var name = (f.get('name') || '').toString().trim();
      var body = 'Name: ' + name + '\nEmail: ' + f.get('email') + '\nAbout: ' + (f.get('need') || '-') + '\n\n' + (f.get('message') || '');
      window.location.href = 'mailto:' + EMAIL + '?subject=' + encodeURIComponent('Hello from ' + (name || 'your website')) + '&body=' + encodeURIComponent(body);
      $('#form-note').hidden = false;
    });
  }

  /* ---- Copy email ----------------------------------------------------------- */
  $$('[data-copy]').forEach(function (b) {
    if (!navigator.clipboard) return;
    var label = b.textContent;
    b.hidden = false;
    b.setAttribute('aria-live', 'polite');
    b.addEventListener('click', function () {
      navigator.clipboard.writeText(b.dataset.copy).then(function () { b.textContent = 'Email copied'; }, function () { b.textContent = 'Could not copy'; })
        .then(function () { setTimeout(function () { b.textContent = label; }, 2500); });
    });
  });

  var year = $('#year');
  if (year) year.textContent = new Date().getFullYear();
})();
