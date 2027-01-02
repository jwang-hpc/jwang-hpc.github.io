document.documentElement.classList.add('js');
// Sections that became pages: keep old in-page links working.
const movedSections={index:{news:'lab.html#news',papers:'publications.html',teaching:'teaching.html'},lab:{people:'people.html'}};
const movedTo=movedSections[location.pathname.split('/').pop().replace('.html','')||'index']?.[location.hash.slice(1)];
if(movedTo)location.replace(movedTo);
const menu=document.querySelector('.menu-toggle'), nav=document.querySelector('#site-nav');
menu?.addEventListener('click',()=>{const open=menu.getAttribute('aria-expanded')!=='true';menu.setAttribute('aria-expanded',String(open));nav.classList.toggle('is-open',open);});
nav?.addEventListener('click',event=>{if(event.target.closest('a')&&window.matchMedia('(max-width:700px)').matches){menu.setAttribute('aria-expanded','false');nav.classList.remove('is-open');}});
document.querySelectorAll('.copy-citation').forEach(button=>button.addEventListener('click',async()=>{try{await navigator.clipboard.writeText(button.previousElementSibling.textContent);button.textContent='Copied';setTimeout(()=>button.textContent='Copy citation',1800);}catch{button.textContent='Select the citation text to copy';}}));
// Photos cannot be saved from the right-click or long-press menu, or dragged out. Text and logos are not affected.
const photoArea='.slide-frame,.portrait,.person-portrait';
for(const type of ['contextmenu','dragstart'])document.addEventListener(type,event=>{if(event.target.closest?.(photoArea))event.preventDefault();});
