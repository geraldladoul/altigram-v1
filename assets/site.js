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
document.querySelectorAll('[data-reel-src]').forEach(start=>{
  start.addEventListener('click',event=>{
    if(event.ctrlKey || event.metaKey || event.shiftKey || event.altKey)return;
    event.preventDefault();
    const player=document.createElement('iframe');
    player.title='Showreel drone de Gérald Ladoul sur YouTube';
    player.referrerPolicy='strict-origin-when-cross-origin';
    player.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';
    player.allowFullscreen=true;
    player.src=start.dataset.reelSrc+'?autoplay=1&playsinline=1&rel=0';
    start.replaceWith(player);
    player.focus();
  });
});
