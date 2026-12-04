document.querySelectorAll('.worldmap').forEach(map => {
  const place = map.querySelector('.worldmap-place');
  const marks = [...map.querySelectorAll('[data-mark]')];
  const radios = [...map.querySelectorAll('input[name="pays-parcours"]')];
  function select(radio) {
    if (!radio) return;
    radio.checked = true;
    marks.forEach(mark => mark.classList.toggle('is-active', mark.dataset.mark === radio.dataset.code));
    place.textContent = radio.value + ' · ' + radio.dataset.region;
  }
  map.addEventListener('change', event => {
    if (radios.includes(event.target)) select(event.target);
  });
  map.addEventListener('click', event => {
    const marker = event.target.closest('[data-mark]');
    if (marker) select(radios.find(radio => radio.dataset.code === marker.dataset.mark));
  });
  select(radios.find(radio => radio.checked));
});
