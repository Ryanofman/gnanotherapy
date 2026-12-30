(function(){
  var EMAIL='gnanotherapy@gmail.com';

  // nav
  var mb=document.getElementById('menu-btn'),nav=document.getElementById('nav');
  if(mb&&nav){
    mb.addEventListener('click',function(){var o=nav.classList.toggle('open');mb.setAttribute('aria-expanded',String(o))});
    nav.addEventListener('click',function(e){if(e.target.tagName==='A'){nav.classList.remove('open');mb.setAttribute('aria-expanded','false')}});
  }

  var y=document.getElementById('year');
  if(y) y.textContent=new Date().getFullYear();

  // Fig. 1: phyllotaxis packing gives an even, organic cluster from a fixed seed.
  var svg=document.getElementById('cluster');
  if(svg){
    var NS='http://www.w3.org/2000/svg',N=92,cells=[];
    function rnd(i){var x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x)}
    var ring=document.createElementNS(NS,'circle');
    ring.setAttribute('cx',130);ring.setAttribute('cy',130);ring.setAttribute('r',122);
    ring.setAttribute('fill','none');ring.setAttribute('stroke','var(--line)');ring.setAttribute('stroke-dasharray','2 5');
    svg.appendChild(ring);
    for(var i=0;i<N;i++){
      var r=11.4*Math.sqrt(i+0.6),a=i*2.39996323,x=130+r*Math.cos(a),yy=130+r*Math.sin(a),k=rnd(i+1);
      var c=document.createElementNS(NS,'circle');
      c.setAttribute('class','cell');c.setAttribute('cx',x.toFixed(1));c.setAttribute('cy',yy.toFixed(1));
      c.setAttribute('r',(4.6+rnd(i+50)*1.5).toFixed(1));c.setAttribute('fill','var(--naive)');
      svg.appendChild(c);
      var p=null;
      if(k>0.34&&i%2===0){
        var pa=rnd(i+9)*6.283;p=document.createElementNS(NS,'circle');
        p.setAttribute('class','np');p.setAttribute('cx',(x+5.6*Math.cos(pa)).toFixed(1));p.setAttribute('cy',(yy+5.6*Math.sin(pa)).toFixed(1));
        p.setAttribute('r',1.9);p.setAttribute('fill','var(--np)');p.style.opacity=0;svg.appendChild(p);
      }
      cells.push({el:c,k:k,np:p});
    }
    var kind=function(state,k){
      if(state==='healthy') return k<0.05?'path':(k<0.20?'nk':(k<0.34?'naive':'treg'));
      if(state==='disease') return k<0.68?'path':(k<0.74?'nk':(k<0.86?'naive':'treg'));
      return k<0.07?'path':(k<0.30?'nk':'treg');
    };
    var titles={healthy:'Healthy lymphoid cluster: protective Tregs predominate, supported by tolerogenic NK cells, with rare self-reactive T cells',
                disease:'Autoimmune lymphoid cluster: pathologic T cells predominate and few protective cells remain',
                treated:'Lymphoid cluster after nanoparticle treatment: Treg predominance restored alongside tolerogenic NK cells, with nanoparticles attached to cells'};
    var btns=[].slice.call(document.querySelectorAll('.state'));
    function show(state){
      cells.forEach(function(c){
        c.el.setAttribute('fill','var(--'+kind(state,c.k)+')');
        if(c.np){c.np.style.opacity=state==='treated'?1:0;c.np.style.transform=state==='treated'?'scale(1)':'scale(.2)'}
      });
      document.getElementById('cluster-title').textContent=titles[state];
      btns.forEach(function(b){b.setAttribute('aria-pressed',String(b.dataset.state===state))});
    }
    btns.forEach(function(b){b.addEventListener('click',function(){show(b.dataset.state)})});
    show('treated');
  }

  // email copy
  var cb=document.getElementById('copy-email');
  if(cb){
    cb.addEventListener('click',function(){
      function done(){cb.textContent='Copied';setTimeout(function(){cb.textContent='Copy'},1800)}
      function fallback(){var r=document.createRange();r.selectNodeContents(document.getElementById('email-text'));var s=getSelection();s.removeAllRanges();s.addRange(r);cb.textContent='Selected'}
      try{navigator.clipboard.writeText(EMAIL).then(done,fallback)}catch(e){fallback()}
    });
  }

  // contact form: drafts an email in the visitor's mail app. Swap for a form endpoint when deployed.
  var form=document.getElementById('contact-form'),status=document.getElementById('form-status');
  if(form){
    form.addEventListener('submit',function(e){
      e.preventDefault();
      var f=form.elements;
      var missing=['first-name','last-name','email','message'].filter(function(id){return !document.getElementById(id).value.trim()});
      if(missing.length){status.textContent='Please complete every field before sending.';document.getElementById(missing[0]).focus();return}
      if(!f.email.checkValidity()){status.textContent='That email address looks incomplete. Check it and try again.';f.email.focus();return}
      var subject='Inquiry from '+f.firstName.value.trim()+' '+f.lastName.value.trim();
      var body=f.message.value.trim()+'\n\n'+f.firstName.value.trim()+' '+f.lastName.value.trim()+'\n'+f.email.value.trim();
      status.textContent='Your email app should open with this message drafted. If it does not, write to '+EMAIL+'.';
      try{location.href='mailto:'+EMAIL+'?subject='+encodeURIComponent(subject)+'&body='+encodeURIComponent(body)}catch(err){}
    });
  }
})();
