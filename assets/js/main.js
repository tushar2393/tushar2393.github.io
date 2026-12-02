(function(){
  document.documentElement.classList.add('js');
  var mq=window.matchMedia('(prefers-reduced-motion: reduce)');

  // theme toggle
  var btn=document.querySelector('.theme-btn');
  if(btn){btn.addEventListener('click',function(){
    var cur=document.documentElement.dataset.theme==='light'?'light':'dark';
    var next=cur==='light'?'dark':'light';
    document.documentElement.dataset.theme=next;
    try{localStorage.setItem('theme',next)}catch(e){}
    btn.setAttribute('aria-pressed',String(next==='light'));
    btn.textContent=next==='light'?'☾':'☀';
  });}

  // sticky header border
  var head=document.querySelector('.site-head');
  if(head){var onScroll=function(){head.classList.toggle('scrolled',window.scrollY>24)};
    window.addEventListener('scroll',onScroll,{passive:true});onScroll();}

  // mobile menu
  var mb=document.querySelector('.menu-btn'),menu=document.getElementById('nav-menu');
  if(mb&&menu){mb.addEventListener('click',function(){
    var open=menu.classList.toggle('open');
    mb.setAttribute('aria-expanded',String(open));
    mb.setAttribute('aria-label',open?'Close menu':'Open menu');
  });
  menu.addEventListener('click',function(e){if(e.target.tagName==='A'){menu.classList.remove('open');mb.setAttribute('aria-expanded','false')}});}

  // fade-up reveals (8px) only when motion is allowed
  if(!mq.matches&&'IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.08,rootMargin:'0px 0px -24px 0px'});
    document.querySelectorAll('.reveal').forEach(function(el){io.observe(el)});
  }else{
    document.querySelectorAll('.reveal').forEach(function(el){el.classList.add('in')});
  }

  // privacy-friendly CTA events (works with Plausible; logs to console otherwise)
  function track(name,props){ if(typeof window.plausible==='function'){window.plausible(name,{props:props});} }
  document.querySelectorAll('[data-cta]').forEach(function(a){
    a.addEventListener('click',function(){track('CTA Click',{cta:a.getAttribute('data-cta'),page:location.pathname});});
  });
})();
