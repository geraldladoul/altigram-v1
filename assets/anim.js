'use strict';
document.querySelectorAll('[data-anim]').forEach(block=>{
  const panels=[...block.querySelectorAll('.ag-transcript li')];
  const choices=[...block.querySelectorAll('[data-at]')];
  const img=block.querySelector('.ag-current img'), caption=block.querySelector('.ag-current figcaption');
  const play=block.querySelector('[data-play]'), back=block.querySelector('[data-back]'), next=block.querySelector('[data-next]');
  const total=Number(block.dataset.duration)*1000, interval=total/panels.length;
  let at=0,timer=null,left=interval,deadline=0;
  block.querySelectorAll('[data-enhanced]').forEach(el=>{el.hidden=false;});
  function render(index,announce=true){
    at=index;const plate=panels[at];img.src=plate.dataset.plate;img.alt=plate.querySelector('strong').textContent;
    caption.setAttribute('aria-live',announce?'polite':'off');
    caption.querySelector('strong').textContent=img.alt;
    caption.querySelector('span').textContent=plate.querySelector('p').textContent;
    choices.forEach((b,i)=>b.setAttribute('aria-current',i===at?'step':'false'));
    back.disabled=at===0; next.disabled=at===panels.length-1;
    block.querySelector('[data-progress]').textContent=(at+1)+' / '+panels.length;
  }
  function stop(){
    if(timer!==null){left=Math.max(100,deadline-performance.now());clearTimeout(timer);timer=null;}
    play.textContent='Reprendre';play.setAttribute('aria-pressed','false');
  }
  function run(){
    play.textContent='Pause';play.setAttribute('aria-pressed','true');deadline=performance.now()+left;
    timer=setTimeout(()=>{
      timer=null;left=interval;
      if(at+1<panels.length){render(at+1,false);run();}
      else {play.textContent='Relire';play.setAttribute('aria-pressed','false');}
    },left);
  }
  function go(index){stop();left=interval;render(index);play.textContent=at===panels.length-1?'Relire':'Lire la suite';}
  choices.forEach((b,i)=>b.addEventListener('click',()=>go(i)));
  back.addEventListener('click',()=>go(Math.max(0,at-1)));
  next.addEventListener('click',()=>go(Math.min(panels.length-1,at+1)));
  play.addEventListener('click',()=>{
    if(timer!==null){stop();return;}
    if(at===panels.length-1 && play.textContent==='Relire'){left=interval;render(0,false);}
    run();
  });
  document.addEventListener('visibilitychange',()=>{if(document.hidden && timer!==null)stop();});
  render(0,false);
  const density=block.querySelector('.ag-density input');
  if(density){
    const output=block.querySelector('output'), issue=block.querySelector('.ag-error');
    const format=new Intl.NumberFormat('fr-FR',{maximumFractionDigits:3});
    function calculate(){
      const raw=density.value.trim(), value=Number(raw.replace(',','.'));
      const ok=/^(?:0|[1-9][0-9]*)(?:[,.][0-9]{1,3})?$/.test(raw) && value>=0.1 && value<=4;
      issue.textContent=raw && !ok?'Saisissez une valeur de 0,1 à 4 t/m³, avec trois décimales au maximum.':'';
      density.setAttribute('aria-invalid',String(!!raw&&!ok));
      output.textContent=ok?'250 m³ × '+format.format(value)+' t/m³ = '+format.format(250*value)+' t estimées':'250 m³ · Masse volumique requise pour estimer le tonnage';
    }
    block.querySelector('[data-density-preset]').addEventListener('click',()=>{density.value='1,8';calculate();});
    density.addEventListener('input',calculate);calculate();
  }
  const ends=block.querySelectorAll('[data-output]');
  function end(name){ends.forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.output===name)));block.querySelectorAll('[data-output-panel]').forEach(p=>{p.hidden=p.dataset.outputPanel!==name;});}
  ends.forEach(b=>b.addEventListener('click',()=>end(b.dataset.output)));
  if(ends.length)end('ortho');
});
