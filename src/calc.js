/* Own & Earn calculator. The arithmetic mirrors src/ownearn.py, and the two are checked against each other before every release.
   Every input is the visitor's own; nothing here is a projection. */
(function(){
  var root=document.getElementById('oe'); if(!root) return;
  var D=JSON.parse(document.getElementById('oe-data').textContent);
  var B=D.buildings, F=D.fields, DEF=D.defaults, HOA=D.hoa;
  var USE={}; D.uses.forEach(function(u){USE[u[0]]=u[1];});
  var $=function(id){return document.getElementById(id);};
  var all=function(q){return Array.prototype.slice.call(document.querySelectorAll(q));};
  var S={}; Object.keys(DEF).forEach(function(k){S[k]=DEF[k];});

  // ---------- arithmetic
  function pmt(P,rate,years){ if(P<=0) return 0; var r=rate/1200,n=years*12; if(r===0) return P/n; return P*r/(1-Math.pow(1+r,-n)); }
  function unit(use,s){
    if(use==='ltr'){ var g=s.rent,v=g*s.vac/100; return {gross:g,less:v,net:g-v,vac:v}; }
    if(use==='str'){ var g2=s.adr*s.nights/12, fees=g2*(s.pf+s.mg)/100, util=(s.prop+s.elec+s.water+s.net+s.sup)/12; return {gross:g2,less:fees+util,net:g2-fees-util,fees:fees,util:util}; }
    return {gross:0,less:0,net:0};
  }
  function compute(s){
    var b=B[s.b], loan=s.price*(1-s.down/100), pi=pmt(loan,s.rate,s.term);
    var tax=b.tax/12, ins=s.ins/12, fixed=tax+HOA+ins+s.upk;
    var ua=unit(s.ua,s), ub=unit(s.ub,s), income=ua.net+ub.net, cost=pi+fixed;
    var nstr=(s.ua==='str'?1:0)+(s.ub==='str'?1:0), nrent=nstr+(s.ua==='ltr'?1:0)+(s.ub==='ltr'?1:0);
    var cash=s.price*s.down/100+s.price*s.cc/100+nstr*s.furn, noi=(income-fixed)*12, ds=pi*12;
    var bal=loan,r=s.rate/1200,prin=0,i,p; for(i=0;i<12;i++){ if(bal<=0) break; p=pi-bal*r; prin+=p; bal-=p; }
    return {loan:loan,pi:pi,tax:tax,hoa:HOA,ins:ins,upk:s.upk,fixed:fixed,cost:cost,ua:ua,ub:ub,income:income,net:income-cost,
      nstr:nstr,nrent:nrent,cash:cash,noi:noi,ds:ds,cap:s.price?noi/s.price*100:0,coc:cash>0?(noi-ds)/cash*100:0,
      dscr:ds>0?noi/ds:null,coverPi:pi>0?income/pi*100:null,coverAll:cost>0?income/cost*100:0,prin:prin};
  }
  window.TPVCalc={compute:compute,defaults:DEF};   // exposed for the automated arithmetic check

  // ---------- formatting
  function usd(x){ var n=Math.round(Math.abs(x)); return (x<-0.5?'\u2212':'')+'$'+n.toLocaleString('en-US'); }
  function pct(x,d){ return (Math.round(x*Math.pow(10,d||0))/Math.pow(10,d||0)).toFixed(d||0)+'%'; }
  function num(x){ return (+(+x).toFixed(3)).toString(); }
  function esc(t){ return String(t).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];}); }

  // ---------- state and controls
  var fmap={}; F.forEach(function(f){fmap[f.id]=f;});
  function clampField(f,v){ v=parseFloat(String(v).replace(/[^0-9.]/g,'')); if(isNaN(v)) v=f.def; v=Math.min(f.max,Math.max(f.min,v)); return +(Math.round(v/f.step)*f.step).toFixed(4); }
  function fill(r,f,v){ r.style.setProperty('--p',((v-f.min)/(f.max-f.min)*100).toFixed(2)+'%'); }
  function paint(f){
    var r=$('oe-r-'+f.id), n=$('oe-n-'+f.id), v=S[f.id];
    r.value=v; fill(r,f,v);
    if(document.activeElement!==n) n.value=(f.step<1? num(v) : Math.round(v).toLocaleString('en-US'));
  }
  function readHash(){
    var h=location.hash.replace(/^#/,''); if(!h) return;
    h.split('&').forEach(function(kv){
      var i=kv.indexOf('='); if(i<0) return; var k=kv.slice(0,i), v=decodeURIComponent(kv.slice(i+1));
      if(k==='b'&&B[v]) S.b=v;
      else if((k==='ua'||k==='ub')&&USE[v]) S[k]=v;
      else if(k==='term'&&/^(15|20|30)$/.test(v)) S.term=+v;
      else if(fmap[k]) S[k]=clampField(fmap[k],v);
    });
  }
  function hashString(){
    var out=[]; Object.keys(DEF).forEach(function(k){ if(S[k]!==DEF[k]) out.push(k+'='+encodeURIComponent(S[k])); });
    return out.join('&');
  }
  var ht; function writeHash(){ clearTimeout(ht); ht=setTimeout(function(){ var h=hashString(); try{ history.replaceState(null,'',h?('#'+h):location.pathname+location.search); }catch(e){} },250); }

  // ---------- rendering
  var NAME={ua:'Unit A',ub:'Unit B'};
  function sideLine(key,use,u){
    var n=NAME[key];
    if(use==='ltr') return {t:n+', long-term tenant',d:usd(S.rent)+' a month, less '+pct(S.vac)+' vacancy',m:u.net};
    if(use==='str') return {t:n+', short-term guests',d:S.nights+' nights at '+usd(S.adr)+', less '+usd(u.fees)+' fees, '+usd(u.util)+' utilities',m:u.net};
    if(use==='live') return {t:n+', your home',d:'',m:0,none:true};
    return {t:n+', family and guests',d:'',m:0,none:true};
  }
  function row(t,tag,d,m,y,cls){
    return '<tr'+(cls?' class="'+cls+'"':'')+'><th scope="row">'+esc(t)+(tag?' <em>'+esc(tag)+'</em>':'')+(d?'<span>'+esc(d)+'</span>':'')+'</th><td>'+m+'</td><td>'+y+'</td></tr>';
  }
  var PLAN={live:'live in ',ltr:'long-term tenant in ',str:'short-term guests in ',own:'family and guests in '};
  function scenarioText(){
    var a=PLAN[S.ua]+'Unit A', b=PLAN[S.ub]+'Unit B';
    return B[S.b].addr+' \u00b7 '+a.charAt(0).toUpperCase()+a.slice(1)+', '+b;
  }
  function headline(c){
    var personal=(S.ua==='live'||S.ua==='own'||S.ub==='live'||S.ub==='own');
    if(c.nrent===0) return {l:'Monthly cost to own',v:usd(c.cost),s:'No rental income in this plan. Choose a rental use for either home to see what rent does to this number.',tone:''};
    if(personal){
      if(c.net<0) return {l:'Your net monthly cost',v:usd(-c.net),s:'Rent pays '+pct(c.coverAll)+' of the monthly cost of owning'+(c.coverPi!==null?', or '+pct(c.coverPi)+' of the mortgage payment':'')+'. Without it you would pay '+usd(c.cost)+' a month.',tone:''};
      return {l:'Monthly income after every cost',v:usd(c.net),s:'Rent covers the whole monthly cost of owning the building, with '+usd(c.net)+' left over.',tone:'up'};
    }
    if(c.net>=0) return {l:'Monthly cash flow',v:usd(c.net),s:'After the mortgage, taxes, dues, insurance and upkeep, and before income taxes.',tone:'up'};
    return {l:'Monthly shortfall',v:usd(-c.net),s:'Rent covers '+pct(c.coverAll)+' of the monthly cost of owning at these numbers.',tone:''};
  }
  function planValue(c){ return c.net<0?(usd(-c.net)+' a month net cost'):('+'+usd(c.net)+' a month'); }
  function render(){
    var c=compute(S), b=B[S.b], h=headline(c);
    $('oe-o-scn').textContent=scenarioText();
    $('oe-o-hl').textContent=h.l; $('oe-o-hv').textContent=h.v; $('oe-o-hv').className='oe-big'+(h.tone?' '+h.tone:''); $('oe-o-hs').textContent=h.s;
    var cov=Math.max(0,Math.min(100,c.coverAll));
    $('oe-o-bar').style.width=cov.toFixed(1)+'%';
    $('oe-o-meter').setAttribute('aria-label','Rental income covers '+pct(c.coverAll)+' of the monthly cost of owning');
    var k1='No rent';
    if(c.nrent){
      if(c.income>=c.cost) k1='Rent covers the full '+usd(c.cost);
      else if(c.coverPi===null) k1='Rent pays '+usd(c.income)+' of '+usd(c.cost);
      else if(c.coverPi>=100) k1='Rent pays '+usd(c.income)+', more than the mortgage';
      else k1='Rent pays '+usd(c.income)+', '+pct(c.coverPi)+' of the mortgage';
    }
    $('oe-o-k1').textContent=k1;
    $('oe-o-k2').textContent=c.net<0?('You pay '+usd(-c.net)):('Left over '+usd(c.net));
    // breakdown
    var a=sideLine('ua',S.ua,c.ua), bb=sideLine('ub',S.ub,c.ub), dash='\u2014', t='';
    t+='<tr class="h"><th scope="col">Income</th><td>Month</td><td>Year</td></tr>';
    [a,bb].forEach(function(x){ t+=row(x.t,'',x.d,x.none?dash:usd(x.m),x.none?dash:usd(x.m*12)); });
    t+='<tr class="h"><th scope="col">Cost of owning</th><td>Month</td><td>Year</td></tr>';
    t+=row('Mortgage',c.loan>0?'principal and interest':'none, cash purchase',c.loan>0?(usd(c.loan)+' at '+num(S.rate)+'% for '+S.term+' years'):'',usd(c.pi),usd(c.pi*12));
    t+=row('Property taxes','2026 bill','',usd(c.tax),usd(b.tax));
    t+=row('Association dues','2026 budget','',usd(c.hoa),usd(c.hoa*12));
    t+=row('Insurance','your estimate','',usd(c.ins),usd(S.ins));
    t+=row('Upkeep reserve','your estimate','',usd(c.upk),usd(c.upk*12));
    t+=row(c.nrent===0?'Cost to own':(c.net<0?'Net cost':'Net income'),'','',usd(Math.abs(c.net)),usd(Math.abs(c.net)*12),'tot');
    $('oe-o-tb').innerHTML=t;
    // measures
    var m='';
    function mi(k,v,d){ m+='<div><dt>'+k+'</dt><dd>'+v+(d?'<span>'+d+'</span>':'')+'</dd></div>'; }
    mi('Cash invested',usd(c.cash),(S.down>=100?'Price':usd(S.price*S.down/100)+' down')+(S.cc?', '+usd(S.price*S.cc/100)+' closing':'')+(c.nstr?', '+usd(c.nstr*S.furn)+' furnishing':''));
    if(c.loan>0) mi('Principal, year one',usd(c.prin),'Payments that become equity');
    if(c.nrent===2){
      mi('Net operating income',usd(c.noi),'A year, before the mortgage');
      mi('Cap rate',pct(c.cap,1),'Operating income over price');
      mi('Cash-on-cash return',pct(c.coc,1),'Cash flow over cash invested');
      if(c.dscr!==null) mi('Debt coverage',c.dscr.toFixed(2)+'\u00d7','Operating income over loan payments');
    } else if(c.nrent===1){
      mi('Rent collected',usd(c.income*12),'A year, after '+(c.nstr?'fees and utilities':'vacancy'));
    }
    $('oe-o-m').innerHTML=m;
    // notes for this plan
    var notes=[];
    if(b.note) notes.push(b.note);
    if(S.down<5) notes.push('Conventional loans on a two-unit home you live in generally need at least 5% down.');
    else if(S.down<20) notes.push('With less than 20% down, lenders usually add mortgage insurance. It is not included here.');
    if(c.nrent===2&&S.down<25) notes.push('Lenders commonly ask for 25% down on a two-unit investment purchase, and price those loans above owner-occupied rates.');
    if(c.nstr) notes.push('Short-term rentals must be registered with the Town of Carroll. Rent is shown before the 8.5% New Hampshire rooms tax, which guests pay, and a cleaning fee charged to guests is assumed to cover cleaning.');
    $('oe-o-notes').innerHTML=notes.map(function(n){return '<li>'+esc(n)+'</li>';}).join('');
    // groups and summaries
    var hasL=(S.ua==='ltr'||S.ub==='ltr'), hasS=(S.ua==='str'||S.ub==='str');
    $('oe-g-ltr').hidden=!hasL; $('oe-g-str').hidden=!hasS; $('oe-g-none').hidden=(hasL||hasS);
    $('oe-o-down').textContent=S.down>=100?'Cash purchase, no loan':(usd(S.price*S.down/100)+' down, '+usd(c.loan)+' loan');
    $('oe-o-occ').textContent=pct(S.nights/365*100)+' of the year, '+usd(S.adr*S.nights)+' before fees';
    $('oe-o-tax').textContent=usd(b.tax)+' a year';
    $('oe-o-taxd').textContent='2026 bills: '+b.bills+'. Assessed at '+usd(b.assessed)+'.';
    $('oe-o-side').textContent=b.name+'. Each home: '+b.side+'.';
    // plans, chips
    all('#oe-presets button').forEach(function(btn){
      var s2={}; Object.keys(S).forEach(function(k){s2[k]=S[k];}); s2.ua=btn.dataset.ua; s2.ub=btn.dataset.ub;
      var on=(btn.dataset.ua===S.ua&&btn.dataset.ub===S.ub)||(btn.dataset.ua===S.ub&&btn.dataset.ub===S.ua);
      btn.setAttribute('aria-pressed',on?'true':'false');
      btn.querySelector('.v').textContent=planValue(compute(s2));
    });
    all('[data-down]').forEach(function(btn){ btn.setAttribute('aria-pressed',(+btn.dataset.down===S.down)?'true':'false'); });
    all('[data-term]').forEach(function(btn){ btn.setAttribute('aria-pressed',(+btn.dataset.term===S.term)?'true':'false'); });
    // mobile bar, share links
    $('oe-bar-l').textContent=h.l; $('oe-bar-v').textContent=h.v;
    var hs=hashString(), link=D.site+'own-and-earn.html'+(hs?'#'+hs:'');
    var msg='I am looking at this Own & Earn plan: '+scenarioText()+'. Price '+usd(S.price)+', '+(S.down>=100?'cash':num(S.down)+'% down at '+num(S.rate)+'% for '+S.term+' years')+'. '+h.l+': '+h.v+'. '+link;
    $('oe-ask').href='contact.html#oe='+encodeURIComponent(msg);
    root.dataset.link=link;
    $('oe-live').textContent=h.l+' '+h.v;
    writeHash(); stick();
  }

  // ---------- wiring
  var shared=/=/.test(location.hash);   // a shared or residence-specific link opens on the calculator itself
  readHash();
  ['b','ua','ub'].forEach(function(k){ var el=$('oe-'+k); el.value=S[k]; el.addEventListener('change',function(){ S[k]=el.value; render(); }); });
  F.forEach(function(f){
    var r=$('oe-r-'+f.id), n=$('oe-n-'+f.id);
    r.addEventListener('input',function(){ S[f.id]=clampField(f,r.value); paint(f); render(); });
    n.addEventListener('input',function(){ var v=parseFloat(n.value.replace(/[^0-9.]/g,'')); if(isNaN(v)) return; S[f.id]=Math.min(f.max,Math.max(f.min,v)); r.value=S[f.id]; fill(r,f,S[f.id]); render(); });
    n.addEventListener('focus',function(){ n.select(); });
    n.addEventListener('blur',function(){ S[f.id]=clampField(f,n.value); paint(f); render(); });
    n.addEventListener('keydown',function(e){ if(e.key==='Enter'){ n.blur(); } });
    paint(f);
  });
  all('#oe-presets button').forEach(function(btn){
    btn.addEventListener('click',function(){ S.ua=btn.dataset.ua; S.ub=btn.dataset.ub; $('oe-ua').value=S.ua; $('oe-ub').value=S.ub; render(); });
  });
  all('[data-down]').forEach(function(btn){ btn.addEventListener('click',function(){ S.down=+btn.dataset.down; paint(fmap.down); render(); }); });
  all('[data-term]').forEach(function(btn){ btn.addEventListener('click',function(){ S.term=+btn.dataset.term; render(); }); });
  $('oe-reset').addEventListener('click',function(){
    Object.keys(DEF).forEach(function(k){S[k]=DEF[k];}); ['b','ua','ub'].forEach(function(k){$('oe-'+k).value=S[k];}); F.forEach(paint); render();
  });
  $('oe-copy').addEventListener('click',function(){
    var link=root.dataset.link, btn=this, label=btn.textContent;
    var done=function(ok){ btn.textContent=ok?'Link copied':'Link is in the address bar'; setTimeout(function(){btn.textContent=label;},2200); };
    var legacy=function(){ var t=document.createElement('textarea'); t.value=link; t.setAttribute('readonly',''); t.style.position='fixed'; t.style.opacity='0'; document.body.appendChild(t); t.select(); var ok=false; try{ ok=document.execCommand('copy'); }catch(e){} document.body.removeChild(t); done(ok); };
    if(navigator.clipboard&&navigator.clipboard.writeText){ navigator.clipboard.writeText(link).then(function(){done(true);},legacy); } else { legacy(); }
  });
  // wide screens: the result panel follows the sliders; if it is taller than the window it rides up just far enough to show its last line
  function stick(){ var o=$('oe-out'); if(window.innerWidth<=1000){ o.style.top=''; return; } o.style.top=Math.min(16,window.innerHeight-o.offsetHeight-16)+'px'; }
  window.addEventListener('resize',stick);
  // small screens: a result bar stays on screen while the sliders are in view and the result panel is not
  var bar=$('oe-bar'), out=$('oe-out');
  if('IntersectionObserver' in window){
    var inCalc=false,inOut=false, upd=function(){ bar.classList.toggle('on',inCalc&&!inOut); };
    new IntersectionObserver(function(es){ inCalc=es[0].isIntersecting; upd(); },{rootMargin:'-20% 0px -20% 0px'}).observe(root);
    new IntersectionObserver(function(es){ inOut=es[0].isIntersecting; upd(); },{threshold:0.12}).observe(out);
  }
  bar.addEventListener('click',function(){ out.scrollIntoView({behavior:'smooth',block:'start'}); });
  render();
  if(shared){ var sec=$('calculator'); if(sec&&sec.scrollIntoView){ setTimeout(function(){ sec.scrollIntoView({behavior:'auto',block:'start'}); },60); } }
})();
