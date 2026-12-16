// Language for the legal, help and error pages: ?lang=de|en forces one, then the last choice
// (localStorage "cl-lang", shared with the landing page), then the browser. No cookies, nothing else is stored.
(function(){
  var d=document,h=d.documentElement,b=d.body;
  function close(){
    d.querySelectorAll('.langsel ul').forEach(function(u){u.hidden=true;});
    d.querySelectorAll('.langsel>button').forEach(function(x){x.setAttribute('aria-expanded','false');});
  }
  function set(l){
    b.classList.remove('show-de','show-en');b.classList.add('show-'+l);h.lang=l;
    d.querySelectorAll('[data-en]').forEach(function(el){
      if(el.dataset.de===undefined)el.dataset.de=el.innerHTML;
      el.innerHTML=l==='en'?el.dataset.en:el.dataset.de;
    });
    d.querySelectorAll('[data-en-label]').forEach(function(el){
      if(el.dataset.deLabel===undefined)el.dataset.deLabel=el.getAttribute('aria-label');
      el.setAttribute('aria-label',l==='en'?el.dataset.enLabel:el.dataset.deLabel);
    });
    d.querySelectorAll('.langsel .cur').forEach(function(c){c.textContent=l.toUpperCase();});
    d.querySelectorAll('.langsel [data-l]').forEach(function(x){x.setAttribute('aria-pressed',x.dataset.l===l);});
    if(h.dataset.titleEn){if(h.dataset.titleDe===undefined)h.dataset.titleDe=d.title;d.title=l==='en'?h.dataset.titleEn:h.dataset.titleDe;}
  }
  var q=/[?&]lang=(de|en)\b/.exec(location.search),s=null;
  try{s=localStorage.getItem('cl-lang');}catch(e){}
  set(q?q[1]:(s||(/^de\b/i.test(navigator.language||'de')?'de':'en')));
  d.querySelectorAll('.langsel').forEach(function(sel){
    var btn=sel.querySelector(':scope>button'),list=sel.querySelector('ul');
    btn.addEventListener('click',function(){var open=list.hidden;close();list.hidden=!open;btn.setAttribute('aria-expanded',open);});
    sel.querySelectorAll('[data-l]').forEach(function(x){
      x.addEventListener('click',function(){try{localStorage.setItem('cl-lang',x.dataset.l);}catch(e){}set(x.dataset.l);close();});
    });
  });
  d.addEventListener('click',function(e){if(!e.target.closest('.langsel'))close();});
  d.addEventListener('keydown',function(e){if(e.key==='Escape')close();});
})();
