// Photo galleries: crossfade with X-marker navigation.
// Home banner: caption shows on hover. News page: each slide has its own caption.
document.querySelectorAll('.banner, .news-gallery').forEach(function (root) {
  const slides = root.querySelectorAll('.slide');
  const stars = root.querySelectorAll('.star');
  // News page captions sit inside each slide, so only the banner needs this
  const caption = root.classList.contains('banner') ? document.querySelector('.banner-caption') : null;
  if (!slides.length) return;
  const INTERVAL = 6000; // time each photo stays up (ms)
  let i = 0, timer = null, hovering = false;

  const show = (n) => {
    slides[i].classList.remove('active');
    stars[i] && stars[i].classList.remove('active');
    i = n;
    slides[i].classList.add('active');
    stars[i] && stars[i].classList.add('active');
    if (caption) caption.textContent = slides[i].dataset.caption || '';
  };
  const stop = () => { clearInterval(timer); timer = null; };
  const start = () => { stop(); if (slides.length > 1) timer = setInterval(() => show((i + 1) % slides.length), INTERVAL); };

  stars.forEach((star, n) => star.addEventListener('click', () => { show(n); if (!hovering) start(); }));

  root.addEventListener('mouseenter', () => { hovering = true; stop(); if (root.classList.contains('banner') && caption) caption.classList.add('show'); });
  root.addEventListener('mouseleave', () => { hovering = false; start(); if (root.classList.contains('banner') && caption) caption.classList.remove('show'); });

  if (caption) caption.textContent = slides[0].dataset.caption || '';
  start();
});

// Newsletter pop-up (home page only). Shows once per visit, after a short delay.
(function () {
  const pop = document.getElementById('newsletter');
  if (!pop) return;
  const DELAY = 7000; // ms before it appears

  let seen = false;
  try { seen = sessionStorage.getItem('ger-newsletter-seen') === '1'; } catch (e) {}
  if (seen) return;

  const close = () => {
    pop.classList.remove('open');
    try { sessionStorage.setItem('ger-newsletter-seen', '1'); } catch (e) {}
  };

  setTimeout(() => pop.classList.add('open'), DELAY);
  pop.querySelector('.newsletter-close').addEventListener('click', close);
  pop.addEventListener('click', (e) => { if (e.target === pop) close(); });
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape') close(); });

  // Placeholder submit — will be connected to Kit later
  pop.querySelector('form').addEventListener('submit', (e) => {
    e.preventDefault();
    pop.classList.add('done');
    setTimeout(close, 2000);
  });
})();

// Product pop-up: clicking a product on the home page or Store shows it here
(function () {
  const pop = document.getElementById('product-pop');
  if (!pop) return;
  const $ = (sel) => pop.querySelector(sel);
  let lastFocus = null;

  const open = (el) => {
    const d = el.dataset;
    $('.product-pop-img').style.backgroundImage = d.img ? 'url("' + d.img + '")' : '';
    $('.product-pop-format').textContent = d.format || '';
    $('.product-pop-name').textContent = d.name || '';
    $('.product-pop-artist').textContent = d.artist || '';
    $('.product-pop-price').textContent = d.price || '';
    $('.product-pop-buy').href = d.buy || '#';
    lastFocus = el;
    pop.hidden = false;
    $('.product-pop-close').focus();
  };
  const close = () => {
    pop.hidden = true;
    if (lastFocus) lastFocus.focus();
  };

  document.querySelectorAll('[data-product]').forEach((el) => {
    el.addEventListener('click', (e) => { e.preventDefault(); open(el); });
  });
  $('.product-pop-close').addEventListener('click', close);
  // Until a product has its Big Cartel link, the button does nothing
  $('.product-pop-buy').addEventListener('click', (e) => { if ($('.product-pop-buy').getAttribute('href') === '#') e.preventDefault(); });
  pop.addEventListener('click', (e) => { if (e.target === pop) close(); });
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && !pop.hidden) close(); });
})();

// Store filters: All Products / Vinyl / CDs
(function () {
  const filters = document.querySelectorAll('.store-filters .filter');
  if (!filters.length) return;
  const products = document.querySelectorAll('.product');
  const apply = (btn) => {
    filters.forEach((b) => b.classList.toggle('active', b === btn));
    const f = btn.dataset.filter;
    products.forEach((p) => p.classList.toggle('hidden', f !== 'all' && p.dataset.category !== f));
  };
  filters.forEach((btn) => btn.addEventListener('click', () => apply(btn)));
  // store.html?filter=vinyl or ?filter=cd opens with that tab selected
  const wanted = new URLSearchParams(location.search).get('filter');
  const match = wanted && document.querySelector('.filter[data-filter="' + wanted + '"]');
  if (match) apply(match);
})();

// Artists page: when there are more artists than fit, the row of squares
// slowly scrolls left on its own and loops. Hovering pauses it.
(function () {
  const vp = document.querySelector('.artist-viewport');
  if (!vp) return;
  const row = vp.querySelector('.artist-row');
  const items = Array.from(row.children);
  if (row.scrollWidth <= vp.clientWidth + 1) return; // everything fits: stay still
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) { vp.classList.add('scrollable'); return; }

  // A second copy of the squares follows the first so the loop has no gap
  items.forEach((el) => {
    const copy = el.cloneNode(true);
    copy.setAttribute('aria-hidden', 'true');
    copy.tabIndex = -1;
    row.appendChild(copy);
  });

  const SPEED = 30; // pixels per second
  let x = 0, last = null, paused = false;
  const setWidth = () => row.children[items.length].offsetLeft - row.children[0].offsetLeft;
  const step = (t) => {
    if (last !== null && !paused) {
      x += ((t - last) / 1000) * SPEED;
      const w = setWidth();
      if (x >= w) x -= w;
      row.style.transform = 'translateX(' + (-x) + 'px)';
    }
    last = t;
    requestAnimationFrame(step);
  };
  vp.addEventListener('mouseenter', () => { paused = true; });
  vp.addEventListener('mouseleave', () => { paused = false; });
  vp.addEventListener('focusin', () => { paused = true; });
  vp.addEventListener('focusout', () => { paused = false; });
  requestAnimationFrame(step);
})();

// Artists page: hovering a name or photo highlights the matching pair
(function () {
  const row = document.querySelector('.artist-row');
  const list = document.querySelector('.artist-names');
  if (!row || !list) return;
  const all = document.querySelectorAll('.artist-row a, .artist-names a');
  all.forEach((el) => {
    el.addEventListener('mouseenter', () => {
      row.classList.add('dim'); list.classList.add('dim');
      all.forEach((x) => x.classList.toggle('lit', x.dataset.artist === el.dataset.artist));
    });
    el.addEventListener('mouseleave', () => {
      row.classList.remove('dim'); list.classList.remove('dim');
      all.forEach((x) => x.classList.remove('lit'));
    });
  });
})();

// Inline newsletter signups (placeholder until connected to Kit)
document.querySelectorAll('.signup-form').forEach((form) => {
  form.addEventListener('submit', (e) => {
    e.preventDefault();
    form.closest('.signup').classList.add('done');
  });
});

// Artist audio player. Each track's audio file goes in its data-src attribute.
(function () {
  const player = document.querySelector('.player');
  if (!player) return;
  const audio = player.querySelector('audio');
  const tracks = [...player.querySelectorAll('.track')];
  const mainBtn = player.querySelector('.player-main');
  const label = player.querySelector('.player-track');
  const bar = player.querySelector('.player-bar');
  const progress = player.querySelector('.player-progress');
  const clock = player.querySelector('.player-clock');
  let current = -1;

  const fmt = (s) => isFinite(s) ? Math.floor(s / 60) + ':' + String(Math.floor(s % 60)).padStart(2, '0') : '0:00';
  const setIcon = (btn, playing) => { btn.innerHTML = '<span class="' + (playing ? 'icon-pause' : 'icon-play') + '"></span>'; };
  const refresh = () => {
    const playing = !audio.paused;
    setIcon(mainBtn, playing);
    tracks.forEach((t, n) => {
      t.classList.toggle('playing', n === current && playing);
      setIcon(t.querySelector('.track-play'), n === current && playing);
    });
  };

  const load = (n) => {
    const t = tracks[n];
    current = n;
    label.textContent = t.querySelector('.track-title').textContent;
    if (!t.dataset.src) {
      label.textContent += ' (audio coming soon)';
      audio.removeAttribute('src');
      refresh();
      return false;
    }
    audio.src = t.dataset.src;
    return true;
  };

  tracks.forEach((t, n) => t.querySelector('.track-play').addEventListener('click', () => {
    if (n === current && !audio.paused) { audio.pause(); return; }
    if (n !== current && !load(n)) return;
    audio.play().catch(() => {});
  }));

  mainBtn.addEventListener('click', () => {
    if (current === -1 && !load(0)) return;
    if (!audio.getAttribute('src')) return;
    audio.paused ? audio.play().catch(() => {}) : audio.pause();
  });

  bar.addEventListener('click', (e) => {
    if (!audio.duration) return;
    const r = bar.getBoundingClientRect();
    audio.currentTime = ((e.clientX - r.left) / r.width) * audio.duration;
  });

  audio.addEventListener('play', refresh);
  audio.addEventListener('pause', refresh);
  audio.addEventListener('timeupdate', () => {
    progress.style.width = audio.duration ? (audio.currentTime / audio.duration) * 100 + '%' : '0';
    clock.textContent = fmt(audio.currentTime);
  });
  audio.addEventListener('ended', () => { if (current + 1 < tracks.length && load(current + 1)) audio.play().catch(() => {}); else refresh(); });
})();
