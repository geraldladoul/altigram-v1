for (const map of document.querySelectorAll('.worldmap')) {
  const place = map.querySelector('.worldmap-place');
  const marks = [...map.querySelectorAll('[data-mark]')];
  const choose = (radio) => {
    if (!radio) return;
    for (const mark of marks) {
      mark.classList.toggle('is-active', mark.dataset.mark === radio.dataset.code);
    }
    place.textContent = radio.value + ' · ' + (radio.dataset.code
      ? radio.dataset.region
      : 'localisation à préciser');
  };
  map.addEventListener('change', (event) => {
    if (event.target.matches('input[name="pays-parcours"]')) choose(event.target);
  });
  choose(map.querySelector('input:checked'));
}
