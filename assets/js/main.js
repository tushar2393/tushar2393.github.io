(function(){
  document.documentElement.classList.add('js');
  var mq=window.matchMedia('(prefers-reduced-motion: reduce)');
  var SUN='<svg class="ic-sun" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="5"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M19.1 4.9l-1.4 1.4M6.3 17.7l-1.4 1.4"/></svg>';
  var MOON='<svg class="ic-moon" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M21 12.8A8.5 8.5 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>';
  var setIcon=function(){ if(btn){btn.innerHTML=document.documentElement.dataset.theme==='light'?MOON:SUN;} };

  // theme toggle
  var btn=document.querySelector('.theme-btn');
  if(btn){btn.addEventListener('click',function(){
    var cur=document.documentElement.dataset.theme==='light'?'light':'dark';
    var next=cur==='light'?'dark':'light';
    document.documentElement.dataset.theme=next;
    try{localStorage.setItem('theme',next)}catch(e){}
    btn.setAttribute('aria-pressed',String(next==='light'));
    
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

// case carousels
document.querySelectorAll('[data-carousel]').forEach(function(c){
  var track=c.querySelector('.car-track'), slides=[].slice.call(track.children),
      dots=c.querySelector('.car-dots'), prev=c.querySelector('.car-prev'), next=c.querySelector('.car-next');
  slides.forEach(function(_,i){
    var d=document.createElement('button'); d.setAttribute('aria-label','Slide '+(i+1));
    d.addEventListener('click',function(){track.scrollTo({left:i*track.clientWidth,behavior:'smooth'})});
    dots.appendChild(d);
  });
  function idx(){return Math.max(0,Math.min(slides.length-1,Math.round(track.scrollLeft/track.clientWidth)))}
  function go(i){track.scrollTo({left:i*track.clientWidth,behavior:'smooth'})}
  prev&&prev.addEventListener('click',function(){go(idx()-1)});
  next&&next.addEventListener('click',function(){go(idx()+1)});
  function sync(){var i=idx();[].forEach.call(dots.children,function(d,j){d.classList.toggle('on',j===i)})}
  track.addEventListener('scroll',sync,{passive:true}); sync();
});
