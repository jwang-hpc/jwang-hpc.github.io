document.documentElement.classList.add('js');
// Sections that became pages: keep old in-page links working.
const movedSections={index:{news:'lab.html#news',papers:'publications.html',teaching:'teaching.html'},lab:{people:'people.html'}};
const movedTo=movedSections[location.pathname.split('/').pop().replace('.html','')||'index']?.[location.hash.slice(1)];
if(movedTo)location.replace(movedTo);
const menu=document.querySelector('.menu-toggle'), nav=document.querySelector('#site-nav');
menu?.addEventListener('click',()=>{const open=menu.getAttribute('aria-expanded')!=='true';menu.setAttribute('aria-expanded',String(open));nav.classList.toggle('is-open',open);});
nav?.addEventListener('click',event=>{if(event.target.closest('a')&&window.matchMedia('(max-width:700px)').matches){menu.setAttribute('aria-expanded','false');nav.classList.remove('is-open');}});
const fontDescriptions={
 roboto:'Roboto: current design. Regular body text with Light headings.',
 'google-sans':'Google Sans headings with system sans-serif body text: previous design.',
 optima:'Optima: previous design for body and headings. Uses installed Optima, with Candara and Source Sans 3 as fallbacks.',
 'source-sans':'Source Sans 3: warm, readable, understated sans-serif alternative.',
 inter:'Inter: crisp and modern, with a clean sans-serif hierarchy.',
 plex:'IBM Plex Sans: a distinctive technical character for systems research.',
 serif:'Source Serif 4 headings with Source Sans 3 body text: contemporary academic typography.',
 palatino:'TeX Gyre Pagella / Palatino: previous design, with locally hosted Pagella for headings and body and Source Sans 3 for navigation.'
};
const params=new URLSearchParams(location.search);
const fontPreview=document.querySelector('.font-preview');
if(params.get('preview')==='fonts'&&fontPreview)fontPreview.hidden=false;
function applyFont(font){
 if(!Object.hasOwn(fontDescriptions,font))return;
 document.body.dataset.font=font;
 if(params.has('font')||params.get('preview')==='fonts'){
  const families={roboto:'Roboto,Arial,sans-serif','google-sans':"'Google Sans',-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,'Helvetica Neue',Arial,sans-serif",system:"-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,'Helvetica Neue',Arial,sans-serif",optima:"Optima,Candara,'Source Sans 3',Arial,sans-serif",'source-sans':"'Source Sans 3',Arial,sans-serif",inter:'Inter,Arial,sans-serif',plex:"'IBM Plex Sans',Arial,sans-serif",serif:"'Source Serif 4',Georgia,serif",palatino:"'TeX Gyre Pagella',Palatino,serif"};
  document.body.style.setProperty('--d-body-font',families[font==='serif'?'source-sans':font==='google-sans'?'system':font]);
  document.body.style.setProperty('--d-heading-font',families[font]);
 }
 document.querySelectorAll('[data-font-choice]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.fontChoice===font)));
 const description=document.querySelector('#font-description');if(description)description.textContent=fontDescriptions[font];
 if(params.has('font')||params.get('preview')==='fonts')document.querySelectorAll('a[href]').forEach(a=>{const raw=a.getAttribute('href');if(raw.startsWith('#')||a.closest('.font-sample-label'))return;const url=new URL(raw,location.href);if(url.origin!==location.origin||!url.pathname.endsWith('.html'))return;url.searchParams.set('font',font);if(params.get('preview')==='fonts')url.searchParams.set('preview','fonts');a.setAttribute('href',url.pathname+url.search+url.hash);});
}
applyFont(params.get('font')||document.body.dataset.font);
document.querySelectorAll('[data-font-choice]').forEach(button=>button.addEventListener('click',()=>{const font=button.dataset.fontChoice;const url=new URL(location.href);url.searchParams.set('font',font);history.replaceState(null,'',url);applyFont(font);}));
document.querySelectorAll('.copy-citation').forEach(button=>button.addEventListener('click',async()=>{try{await navigator.clipboard.writeText(button.previousElementSibling.textContent);button.textContent='Copied';setTimeout(()=>button.textContent='Copy citation',1800);}catch{button.textContent='Select the citation text to copy';}}));
// Photos cannot be saved from the right-click or long-press menu, or dragged out. Text and logos are not affected.
const photoArea='.slide-frame,.portrait,.person-portrait,.person-dialog-photo';
for(const type of ['contextmenu','dragstart'])document.addEventListener(type,event=>{if(event.target.closest?.(photoArea))event.preventDefault();});
