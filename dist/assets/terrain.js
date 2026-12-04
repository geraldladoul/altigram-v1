(() => {
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)');
  const duration = 4200;
  document.querySelectorAll('figure[data-terrain-scene]').forEach((frame) => {
    const controls = frame.querySelector('.terrain-controls');
    const button = frame.querySelector('.terrain-play');
    const slider = frame.querySelector('input[type=range]');
    const before = frame.querySelector('.terrain-before img');
    let fraction = 1;
    let animation = 0;
    let started = 0;
    let seen = false;

    function display(value) {
      fraction = Math.max(0, Math.min(1, value));
      const percent = Math.round(fraction * 100);
      frame.style.setProperty('--progress', (fraction * 108 - 4) + '%');
      frame.dataset.state = fraction === 1 ? 'complete' : 'active';
      slider.value = String(percent);
      slider.setAttribute('aria-valuetext', percent + ' % du relevé');
    }
    function stop() {
      cancelAnimationFrame(animation);
      animation = 0;
      button.textContent = fraction === 1 ? 'Rejouer' : 'Reprendre';
    }
    function tick(now) {
      display((now - started) / duration);
      if (fraction < 1) animation = requestAnimationFrame(tick);
      else stop();
    }
    function play() {
      if (fraction === 1) display(0);
      started = performance.now() - fraction * duration;
      button.textContent = 'Pause';
      animation = requestAnimationFrame(tick);
    }
    function setup() {
      if (frame.hasAttribute('data-ready') || !before.naturalWidth) return;
      frame.setAttribute('data-ready', '');
      display(1);
      controls.hidden = false;
      button.addEventListener('click', () => {
        seen = true;
        if (animation) stop();
        else play();
      });
      slider.addEventListener('input', () => {
        seen = true;
        display(Number(slider.value) / 100);
        stop();
      });
      reduced.addEventListener?.('change', () => {
        if (reduced.matches) { display(1); stop(); }
      });
      if ('IntersectionObserver' in window) {
        const observer = new IntersectionObserver(([entry]) => {
          if (entry.isIntersecting && !seen) {
            seen = true;
            if (!reduced.matches) play();
          } else if (!entry.isIntersecting && animation) stop();
        }, {threshold: 0.25});
        observer.observe(frame);
      }
    }
    if (before.complete) setup();
    else before.addEventListener('load', setup, {once:true});
  });
})();
