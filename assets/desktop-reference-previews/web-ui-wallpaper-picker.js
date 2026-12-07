(()=>{'use strict';
const data=window.WEB_UI_BACKGROUNDS;
if(!data||!data.concept_only)return;
const desktop=document.documentElement.dataset.webuiDesktop||document.body.dataset.webuiDesktop;
if(!desktop)return;
const group=data.groups.find(g=>g.id===desktop);
if(!group)return;
const records=data.forDesktop(desktop);
if(desktop==='freewin11')records.unshift({id:'freewin11-fluent-3840x2160',label:'FreeWin11 · Fluent 4K',asset:'/assets/wallpapers/freewin11-fluent-3840x2160.svg',primary_edition:'shared'});
if(desktop==='octavian-aurora')records.unshift({id:'octavian-aurora-brand',label:'OctavianOS · Aurora Octopus',asset:'/apps/octavianos/aurora/assets/octavian-octopus-aurora.svg',primary_edition:'octavian'});
if(desktop==='octavian-marine')records.unshift({id:'octavian-marine-brand',label:'OctavianOS · Marine Ocean Glass',asset:'/apps/octavianos/marine/assets/marine-desktop.svg',primary_edition:'octavian'});
if(!records.length)return;
const target=document.querySelector('[data-wallpaper-target]');
const button=document.querySelector('[data-wallpaper-button]');
const options=document.querySelector('[data-wallpaper-options]');
if(!target||!button||!options)return;
let status=document.querySelector('[data-wallpaper-toast]');
if(!status){status=document.createElement('div');status.className='webui-wallpaper-toast';status.setAttribute('role','status');status.setAttribute('aria-live','polite');document.body.appendChild(status)}
const esc=value=>String(value).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const sectionLabels={chimera:'Chimera primary',octavian:'Octavian primary',shared:'Shared across editions'};
const wallpaperFallbacks={aurora:'/assets/wallpapers/aurora-glass-gallery.svg',marine:'/assets/wallpapers/marine-blue-gallery.svg',freewin11:'/assets/wallpapers/freewin11-fluent-3840x2160.svg',freexp:'/assets/wallpapers/freexp-classic-gallery.svg','octavian-aurora':'/apps/octavianos/aurora/assets/octavian-octopus-aurora.svg','octavian-marine':'/apps/octavianos/marine/assets/marine-desktop.svg',linuxkoronos:'/assets/wallpapers/aurora-glass-gallery.svg'};
const sections=[...new Set(records.map(record=>record.primary_edition))];
options.innerHTML=sections.map(primary=>{
  const list=records.filter(record=>record.primary_edition===primary);
  return '<div class="webui-wallpaper-section">'+esc(sectionLabels[primary]||primary)+'</div>'+list.map(record=>'<button type="button" data-wallpaper="'+esc(record.id)+'" aria-pressed="false"><img loading="lazy" src="'+esc(record.asset)+'" alt=""><span>'+esc(record.label)+'</span></button>').join('');
}).join('');
options.querySelectorAll('img').forEach(img=>{img.addEventListener('error',()=>{img.style.display='none';img.parentElement.style.background='linear-gradient(135deg,#12304b,#246b91 52%,#13243e)';},{once:true});});
function notify(message){status.textContent=message;status.classList.add('show');clearTimeout(notify.timer);notify.timer=setTimeout(()=>status.classList.remove('show'),2200)}
function apply(record,announce){
  const fallback=wallpaperFallbacks[desktop]||wallpaperFallbacks.aurora;
  const probe=new Image();
  probe.onload=()=>{
    target.style.backgroundImage='url("'+record.asset+'"),url("'+fallback+'"),linear-gradient(135deg,#12304b,#246b91 52%,#13243e)';
    target.dataset.wallpaperActive=record.id;
    if(announce)notify('Wallpaper applied: '+record.label);
  };
  probe.onerror=()=>{
    target.style.backgroundImage='url("'+fallback+'"),linear-gradient(135deg,#12304b,#246b91 52%,#13243e)';
    target.dataset.wallpaperActive='edition-fallback';
    if(announce)notify('Using the edition fallback wallpaper for '+record.label);
  };
  probe.src=record.asset;
  options.querySelectorAll('[data-wallpaper]').forEach(button=>button.setAttribute('aria-pressed',String(button.dataset.wallpaper===record.id)));
}
button.setAttribute('aria-expanded','false');
button.addEventListener('click',()=>{
  const opening=options.hasAttribute('hidden');
  if(opening)options.removeAttribute('hidden');else options.setAttribute('hidden','');
  button.setAttribute('aria-expanded',String(opening));
});
options.addEventListener('click',event=>{
  const choice=event.target.closest('[data-wallpaper]');
  if(!choice)return;
  const record=records.find(item=>item.id===choice.dataset.wallpaper);
  if(!record)return;
  apply(record,true);
  options.setAttribute('hidden','');
  button.setAttribute('aria-expanded','false');
});
document.addEventListener('click',event=>{
  if(!event.target.closest('.webui-wallpaper-picker')){
    options.setAttribute('hidden','');
    button.setAttribute('aria-expanded','false');
  }
});
const attachedDefaults={freewin11:'webui-18','octavian-aurora':'webui-13','octavian-marine':'webui-15'}; const editionDefault=attachedDefaults[desktop]||(desktop==='freewin11'?'freewin11-fluent-3840x2160':desktop==='octavian-aurora'?'octavian-aurora-brand':desktop==='octavian-marine'?'octavian-marine-brand':group.default);
apply(records.find(record=>record.id===editionDefault)||records[0],false);
})();
