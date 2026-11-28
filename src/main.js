(function(){
  var b=document.querySelector('.burger'),n=document.querySelector('nav.main');
  if(b){b.addEventListener('click',function(){n.classList.toggle('open')})}

  var h=document.querySelector('header.site');
  addEventListener('scroll',function(){h&&h.classList.toggle('scrolled',scrollY>20)},{passive:true});

  var els=document.querySelectorAll('.rv');
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12});
    els.forEach(function(el){io.observe(el)});
  }else{els.forEach(function(el){el.classList.add('in')})}

  var f=document.getElementById('teklif');
  if(f){
    f.addEventListener('submit',function(ev){
      ev.preventDefault();
      var d=new FormData(f),t='Merhaba, web sitenizden teklif almak istiyorum.\n';
      [['ad','Ad Soyad'],['tel','Telefon'],['ilce','İlçe'],['hizmet','Hizmet'],['bina','Bina türü'],['hacim','Depo hacmi'],['mesaj','Not']].forEach(function(k){
        var v=(d.get(k[0])||'').toString().trim(); if(v) t+='\n'+k[1]+' - '+v;
      });
      window.open('https://wa.me/905360276866?text='+encodeURIComponent(t),'_blank');
    });
  }
})();
