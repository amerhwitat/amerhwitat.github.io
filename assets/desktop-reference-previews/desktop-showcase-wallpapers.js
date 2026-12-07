(()=>{'use strict';
const data=window.WEB_UI_BACKGROUNDS;
if(!data||!Array.isArray(data.records))return;
const attachmentIds=['ref-03','ref-10','ref-11','webui-03','webui-04','webui-05','webui-06','webui-09','webui-10','webui-11','webui-12','webui-13','webui-14','webui-15','webui-16','webui-17','webui-18'];
const artworks=attachmentIds.map(id=>data.records.find(record=>record.id===id)).filter(Boolean);
const screen=document.querySelector('#main-screen');
const hero=document.querySelector('.hero');
if(!screen||!hero||!artworks.length)return;
const defaults={aurora:'webui-13',marine:'webui-15',seelen:'webui-18',koronos:'webui-09',nova:'webui-16',mobile:'webui-17'};
const page=document.querySelector('main.page');
const style=document.createElement('link');style.rel='stylesheet';style.href='/assets/desktop-reference-previews/desktop-showcase-wallpapers.css';document.head.appendChild(style);
const shelf=document.createElement('section');shelf.className='showcase-wallpaper-library';shelf.setAttribute('aria-labelledby','showcase-wallpaper-title');
shelf.innerHTML='<h2 id="showcase-wallpaper-title">Attached desktop backgrounds</h2><p>Choose any of the supplied images for the selected desktop. Your choice is remembered separately for each preview.</p><div class="showcase-wallpaper-grid" role="group" aria-label="Choose a supplied desktop background"></div>';
hero.insertAdjacentElement('afterend',shelf);
const grid=shelf.querySelector('.showcase-wallpaper-grid');
const esc=value=>String(value).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
grid.innerHTML=artworks.map(record=>'<button class="showcase-wallpaper-choice" type="button" data-artwork="'+esc(record.id)+'" aria-pressed="false"><img loading="lazy" src="'+esc(record.asset)+'" alt=""><span>'+esc(record.label)+'</span></button>').join('');
const profiles=['aurora','marine','seelen','koronos','nova','mobile'];
const lookup=id=>artworks.find(record=>record.id===id)||artworks[0];
function profile(){return document.querySelector('[data-select][aria-pressed="true"]')?.dataset.select||'aurora'}
function apply(record,id){
  const key='desktop-showcase-wallpaper:'+id;
  try{localStorage.setItem(key,record.id)}catch{}
  screen.style.backgroundImage='linear-gradient(145deg,rgba(3,10,22,.20),rgba(3,10,22,.42)),url("'+record.asset+'")';
  screen.style.backgroundSize='cover';screen.style.backgroundPosition='center';screen.dataset.wallpaperActive=record.id;
  const mini=document.querySelector('.mini[data-style="'+id+'"]');
  if(mini){mini.style.backgroundImage='linear-gradient(145deg,rgba(3,10,22,.10),rgba(3,10,22,.3)),url("'+record.asset+'")';mini.style.backgroundSize='cover';mini.style.backgroundPosition='center'}
  grid.querySelectorAll('[data-artwork]').forEach(button=>button.setAttribute('aria-pressed',String(button.dataset.artwork===record.id)));
}
function applyProfile(id){let saved;try{saved=localStorage.getItem('desktop-showcase-wallpaper:'+id)}catch{}apply(lookup(saved||defaults[id]||artworks[0].id),id)}
grid.addEventListener('click',event=>{const button=event.target.closest('[data-artwork]');if(button)apply(lookup(button.dataset.artwork),profile())});
document.querySelectorAll('[data-select]').forEach(button=>button.addEventListener('click',()=>applyProfile(button.dataset.select)));
document.querySelectorAll('.mini[data-style]').forEach(mini=>{if(profiles.includes(mini.dataset.style))apply(lookup(defaults[mini.dataset.style]),mini.dataset.style)});
applyProfile(profile());
})();

