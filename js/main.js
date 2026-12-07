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
