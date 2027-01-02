// Lab home slideshow: changes by itself every few seconds, in a loop, until it is paused.
(() => {
  const show = document.querySelector('.slideshow');
  const controls = show?.querySelector('.slide-controls');
  if (!controls) return;
  const SECONDS = 6;
  const frame = show.querySelector('.slide-frame');
  const slides = [...show.querySelectorAll('.slide')];
  const dots = [...show.querySelectorAll('.slide-dot')];
  const toggle = show.querySelector('.slide-toggle');
  let current = 0, timer, hovered = false, focused = false;
  let playing = !matchMedia('(prefers-reduced-motion: reduce)').matches;
  function go(index) {
    current = (index + slides.length) % slides.length;
    slides.forEach((slide, i) => {
      slide.classList.toggle('is-current', i === current);
      if (i === current) slide.removeAttribute('aria-hidden'); else slide.setAttribute('aria-hidden', 'true');
    });
    dots.forEach((dot, i) => { if (i === current) dot.setAttribute('aria-current', 'true'); else dot.removeAttribute('aria-current'); });
    schedule();
  }
  function schedule() {
    clearTimeout(timer);
    show.classList.toggle('is-paused', !playing);
    toggle.setAttribute('aria-label', playing ? 'Pause the slideshow' : 'Play the slideshow');
    if (playing && !hovered && !focused && !document.hidden) timer = setTimeout(() => go(current + 1), SECONDS * 1000);
  }
  toggle.addEventListener('click', () => { playing = !playing; schedule(); });
  dots.forEach((dot, i) => dot.addEventListener('click', () => go(i)));
  // Wait while someone is looking closely: pointer over the picture, or keyboard focus on a control.
  frame.addEventListener('pointerenter', event => { if (event.pointerType === 'mouse') { hovered = true; schedule(); } });
  frame.addEventListener('pointerleave', () => { hovered = false; schedule(); });
  controls.addEventListener('focusin', event => { focused = event.target.matches(':focus-visible'); schedule(); });
  controls.addEventListener('focusout', () => { focused = false; schedule(); });
  document.addEventListener('visibilitychange', schedule);
  let start;
  frame.addEventListener('touchstart', event => { start = event.touches.length === 1 ? event.touches[0] : null; }, { passive: true });
  frame.addEventListener('touchend', event => {
    if (!start) return;
    const x = event.changedTouches[0].clientX - start.clientX, y = event.changedTouches[0].clientY - start.clientY;
    if (Math.abs(x) > 40 && Math.abs(x) > Math.abs(y)) go(current + (x < 0 ? 1 : -1));
    start = null;
  });
  controls.hidden = false;
  schedule();
})();
