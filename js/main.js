// Banner gallery: hazy crossfade, star navigation, caption on hover
(function () {
  const banner = document.querySelector('.banner');
  if (!banner) return;
  const slides = banner.querySelectorAll('.slide');
  const stars = banner.querySelectorAll('.star');
  const caption = document.querySelector('.banner-caption');
  const INTERVAL = 6000; // time each photo stays up (ms)
  let i = 0, timer = null, hovering = false;

  const show = (n) => {
    slides[i].classList.remove('active');
    stars[i] && stars[i].classList.remove('active');
    i = n;
    slides[i].classList.add('active');
    stars[i] && stars[i].classList.add('active');
    caption.textContent = slides[i].dataset.caption || '';
  };
  const start = () => { stop(); if (slides.length > 1) timer = setInterval(() => show((i + 1) % slides.length), INTERVAL); };
  const stop = () => { clearInterval(timer); timer = null; };

  stars.forEach((star, n) => star.addEventListener('click', () => { show(n); if (!hovering) start(); }));

  banner.addEventListener('mouseenter', () => { hovering = true; stop(); caption.classList.add('show'); });
  banner.addEventListener('mouseleave', () => { hovering = false; start(); caption.classList.remove('show'); });

  caption.textContent = slides[0].dataset.caption || '';
  start();
})();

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

// Contact form: opens the visitor's email app with the message filled in
(function () {
  const form = document.querySelector('.contact-form');
  if (!form) return;
  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const d = new FormData(form);
    const subject = encodeURIComponent('Message from ' + d.get('name'));
    const body = encodeURIComponent(d.get('message') + '\n\n— ' + d.get('name') + ' (' + d.get('email') + ')');
    window.location.href = 'mailto:' + form.dataset.to + '?subject=' + subject + '&body=' + body;
  });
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
