(()=>{'use strict';
const manifestUrl='/assets/desktop-reference-previews/references/manifest.json';
fetch(manifestUrl).then(r=>{if(!r.ok)throw new Error('reference manifest unavailable');return r.json()}).then(data=>{
 const page=document.querySelector('main.page'), hero=document.querySelector('.hero');if(!page||!hero||!Array.isArray(data.references))return;
 const section=document.createElement('section');section.className='reference-gallery';section.setAttribute('aria-labelledby','reference-gallery-title');
 const heading=document.createElement('div');heading.innerHTML='<h2 id="reference-gallery-title"></h2><p></p>';heading.querySelector('h2').textContent=data.title||'Reference screenshots';heading.querySelector('p').textContent='Supplied images used as visual references for the desktop, boot, recovery and VoiceConnect interfaces.';section.appendChild(heading);
 const grid=document.createElement('div');grid.className='reference-gallery-grid';
 for(const item of data.references){const card=document.createElement('a');card.className='reference-gallery-card';card.href=item.asset;card.target='_blank';card.rel='noopener';card.setAttribute('aria-label',item.title+' — open full image');const img=document.createElement('img');img.src=item.asset;img.alt=item.title;img.loading='lazy';const meta=document.createElement('span');meta.innerHTML='<strong></strong><small></small>';meta.querySelector('strong').textContent=item.title;meta.querySelector('small').textContent=item.kind;card.append(img,meta);grid.appendChild(card)}
 section.appendChild(grid);hero.insertAdjacentElement('afterend',section);
}).catch(()=>{});
})();

