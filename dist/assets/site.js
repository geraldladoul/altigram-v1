'use strict';
const menuButton = document.querySelector('.menu-button');
const menu = document.getElementById('main-nav');
function toggleMenu(open) {
  menu.classList.toggle('open',open);
  menuButton.setAttribute('aria-expanded',String(open));
  menuButton.setAttribute('aria-label',open ? 'Fermer le menu' : 'Ouvrir le menu');
}
menuButton?.addEventListener('click',()=>toggleMenu(menuButton.getAttribute('aria-expanded')!=='true'));
document.addEventListener('keydown',event=>{
  if(event.key==='Escape' && menu?.classList.contains('open')) {
    toggleMenu(false);
    menuButton.focus();
  }
});
document.addEventListener('click',event=>{
  if(menu?.classList.contains('open') && !event.target.closest('.mast')) toggleMenu(false);
});
const sectorChoice=document.getElementById('sector-select');
sectorChoice?.addEventListener('change',()=>{
  document.querySelectorAll('[data-sector-panel]').forEach(panel=>{
    panel.hidden=panel.dataset.sectorPanel!==sectorChoice.value;
  });
});
