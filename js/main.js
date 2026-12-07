// Banner gallery: hazy crossfade between slides
(function () {
  const slides = document.querySelectorAll('.banner .slide');
  if (slides.length < 2) return;
  let i = 0;
  setInterval(() => {
    slides[i].classList.remove('active');
    i = (i + 1) % slides.length;
    slides[i].classList.add('active');
  }, 6000); // time each photo stays up (ms)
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
