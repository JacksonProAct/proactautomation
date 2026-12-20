(function(){
  var cv=document.getElementById('simCanvas'); if(!cv||!cv.getContext) return;
  var ctx=cv.getContext('2d'), W=560, H=300, BELT=212, SP=62;
  var FILL=88, CAP=172, LAB=256, CODE=336, VIS=414, REJ=490;
  var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var bp=0, ca=0, la=0, running=!reduce, visible=true, v=140, bottles=[], travelled=SP, queued=null, t=0, good=0, rej=0, flash=0, puff=0, ink=0, tag=null;
  var el=function(id){return document.getElementById(id);};
  var sGood=el('sGood'), sRej=el('sRej'), sBpm=el('sBpm'), alarm=el('simAlarm'), runBtn=el('simRun'), state=el('simState');
  var NAMES={fill:'Low fill',cap:'Missing cap',label:'No label',code:'No date code'};
  var FONT='400 11px VT323, monospace, sans-serif';
  function rr(x,y,w,h,r){ctx.beginPath();ctx.moveTo(x+r,y);ctx.arcTo(x+w,y,x+w,y+h,r);ctx.arcTo(x+w,y+h,x,y+h,r);ctx.arcTo(x,y+h,x,y,r);ctx.arcTo(x,y,x+w,y,r);ctx.closePath();}
  function size(){var r=window.devicePixelRatio||1, w=cv.clientWidth||W; cv.width=Math.round(w*r); cv.height=Math.round(w*H/W*r); ctx.setTransform(cv.width/W,0,0,cv.height/H,0,0); draw();}
  function setAlarm(txt,cls){alarm.textContent=txt; alarm.className='alarm'+(cls?' '+cls:'');}
  function setRun(on){running=on; runBtn.textContent=on?'Stop line':'Start line'; runBtn.classList.toggle('stopped',!on); state.classList.toggle('off',!on); state.innerHTML=on?'<i class="dot"></i>Running':'<i class="dot off"></i>Stopped'; setAlarm(on?'All stations OK':'Line stopped. Press start to run.', on?'':'warn');}
  function inWin(a,b){for(var i=0;i<bottles.length;i++){var o=bottles[i]; if(!o.falling&&o.x>=a&&o.x<=b) return o;} return null;}
  var F={x:FILL-22,d:0,cur:null,pour:false}, C={x:CAP-16,d:0,cur:null,t:0};
  function ease(cur,tgt,k,dt){return cur+(tgt-cur)*(1-Math.exp(-k*dt));}
  function nextFor(a,b,done){var best=null; for(var i=0;i<bottles.length;i++){var o=bottles[i]; if(o.falling||done(o)||o.x>b-4) continue; if(o.x>=a-SP&&(!best||o.x>best.x)) best=o;} return best;}
  function track(A,a,b,done,kx,kd,dt){
    if(!(A.cur&&A.d>0.04&&A.cur.x<=b)) A.cur=nextFor(a,b,done);
    var o=A.cur, tx=o?Math.max(a,Math.min(b,o.x)):a;
    if(o&&o.x>=a&&o.x<=b&&Math.abs(A.x-o.x)<6) A.x+=v*dt;
    A.x=ease(A.x,tx,kx,dt);
    var ok=o&&!done(o)&&o.x>=a&&o.x<=b-5&&Math.abs(A.x-o.x)<1.5;
    A.d=ease(A.d,ok?1:0,kd,dt);
    if(o&&o.x>b-5) A.d=ease(A.d,0,kd*1.5,dt);
    return ok&&A.d>0.92?o:null;
  }
  function actuators(dt){
    var sc=v/100; var fo=track(F,FILL-22,FILL+22,function(o){return o.fd;},16*sc,26*sc,dt);
    F.pour=false; if(fo){fo.fill=Math.min(fo.target,fo.fill+dt*v/13); F.pour=fo.fill<fo.target; if(fo.fill>=fo.target) fo.fd=1;}
    var co=track(C,CAP-16,CAP+16,function(o){return o.c;},18*sc,30*sc,dt);
    if(co){co.ct=(co.ct||0)+dt; if(co.ct>0.05/sc){co.capped=co.fault!=='cap'; co.c=1;}}
  }
  function housing(x,label,active,w){
    w=w||60; active=active&&running; ctx.fillStyle='#16213B'; rr(x-w/2,26,w,78,8); ctx.fill();
    ctx.strokeStyle=active?'rgba(84,169,220,0.9)':'rgba(255,255,255,0.14)'; ctx.lineWidth=1.2; ctx.stroke();
    ctx.fillStyle='#B4C3DA'; ctx.font=FONT; ctx.textAlign='center';
    var parts=label.split(' '); parts.forEach(function(p,i){ctx.fillText(p,x,44+i*11);});
    ctx.fillStyle=active?'#3DDC97':'rgba(255,255,255,0.22)'; ctx.beginPath(); ctx.arc(x+w/2-8,34,2.8,0,7); ctx.fill();
  }
  function bottle(b){
    var x=b.x, y=b.y; ctx.save();
    if(b.falling){ctx.translate(x,y-20); ctx.rotate(b.rot); ctx.translate(-x,-(y-20)); ctx.globalAlpha=Math.max(0,1-(y-BELT)/110);}
    var lh=34*b.fill; if(lh>0){ctx.fillStyle='#F2A33A'; ctx.fillRect(x-9,y-2-lh,18,lh);}
    ctx.strokeStyle='rgba(190,225,250,0.85)'; ctx.lineWidth=1.4; rr(x-10,y-40,20,40,4); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(x-4,y-40); ctx.lineTo(x-4,y-48); ctx.moveTo(x+4,y-40); ctx.lineTo(x+4,y-48); ctx.stroke();
    if(b.capped){ctx.fillStyle='#3D92D2'; ctx.fillRect(x-5.5,y-53,11,6);}
    if(b.labelled){ctx.fillStyle='#F4F7FB'; ctx.fillRect(x-10,y-30,20,15); ctx.fillStyle='#2352A3'; ctx.fillRect(x-10,y-27,20,3);
      if(b.coded){ctx.fillStyle='#0B111E'; ctx.fillRect(x-7,y-21,14,1.4); ctx.fillRect(x-7,y-18.5,10,1.4);}}
    ctx.restore();
  }
  function draw(){
    ctx.clearRect(0,0,W,H);
    // FILLER: nozzle carriage tracks the bottle, dips into the neck, fills, lifts and glides back
    housing(FILL,'FILLER',F.d>0.1);
    var tip=BELT-74+30*F.d;
    ctx.fillStyle='#2A3A60'; ctx.fillRect(FILL-28,104,56,5);
    ctx.fillStyle='#8FA3C2'; ctx.fillRect(F.x-6,109,12,8); ctx.fillRect(F.x-2,117,4,tip-117);
    if(F.pour&&F.cur){ctx.fillStyle='#F2A33A'; var bot=BELT-2-34*F.cur.fill; if(bot>tip) ctx.fillRect(F.x-1,tip,2,bot-tip);}
    // CAPPER: chuck tracks the bottle, lowers the cap on, spins it down, lifts and returns
    housing(CAP,'CAPPER',C.d>0.1);
    var cy=BELT-86+24*C.d;
    ctx.fillStyle='#2A3A60'; ctx.fillRect(CAP-22,104,44,5);
    ctx.fillStyle='#8FA3C2'; ctx.fillRect(C.x-3,109,6,cy-109); ctx.fillRect(C.x-8,cy,16,8);
    if(!(C.cur&&(C.cur.capped||C.cur.fault==='cap'))){ctx.fillStyle='#3D92D2'; ctx.fillRect(C.x-5.5,cy+8,11,6);}
    if(C.d>0.85&&C.cur&&!C.cur.capped){ctx.strokeStyle='rgba(84,169,220,0.9)'; ctx.lineWidth=1.2; ctx.beginPath(); ctx.arc(C.x,cy+6,12,ca,ca+2); ctx.stroke();}
    // LABELLER: reel unwinds onto an applicator pad
    var lb=inWin(LAB-12,LAB+12); housing(LAB,'LABELLER',!!lb);
    ctx.strokeStyle='rgba(244,247,251,0.8)'; ctx.lineWidth=5; ctx.beginPath(); ctx.arc(LAB,78,11,0,7); ctx.stroke(); ctx.lineWidth=1.2;
    var a=la; ctx.strokeStyle='#8FA3C2'; ctx.beginPath(); ctx.moveTo(LAB,78); ctx.lineTo(LAB+Math.cos(a)*9,78+Math.sin(a)*9); ctx.stroke();
    ctx.fillStyle='#8FA3C2'; ctx.fillRect(LAB+14,104,5,72); ctx.fillStyle='#F4F7FB'; ctx.fillRect(LAB+12,BELT-32,8,15);
    // DATE CODER: inkjet head prints the batch and best-before onto the label
    var db=inWin(CODE-8,CODE+8); housing(CODE,'DATE CODER',!!db);
    ctx.fillStyle='#8FA3C2'; ctx.fillRect(CODE+14,104,5,60); ctx.fillStyle='#2A3A60'; rr(CODE+8,BELT-36,16,14,3); ctx.fill(); ctx.strokeStyle='rgba(255,255,255,0.2)'; ctx.stroke();
    if(ink>0){ctx.fillStyle='rgba(11,17,30,0.9)'; for(var k=0;k<5;k++){ctx.fillRect(CODE+6-k*2.5,BELT-26+(k%2)*3,1.5,1.5);}}
    // VISION: camera checks fill, cap, label and date code
    ctx.fillStyle='#B4C3DA'; ctx.font=FONT; ctx.textAlign='center'; ctx.fillText('VISION',VIS,18);
    ctx.fillStyle='#8FA3C2'; ctx.fillRect(VIS-2,24,4,52); ctx.fillStyle='#16213B'; rr(VIS-17,76,34,26,6); ctx.fill(); ctx.strokeStyle='rgba(255,255,255,0.18)'; ctx.stroke();
    ctx.fillStyle=flash>0?'#9FD0F0':'#2352A3'; ctx.beginPath(); ctx.arc(VIS,102,5,0,7); ctx.fill();
    if(flash>0){ctx.fillStyle='rgba(159,208,240,'+(0.3*flash/0.25)+')'; ctx.beginPath(); ctx.moveTo(VIS-4,106); ctx.lineTo(VIS-22,BELT); ctx.lineTo(VIS+22,BELT); ctx.lineTo(VIS+4,106); ctx.closePath(); ctx.fill();}
    // REJECT: air blast into the bin
    ctx.fillStyle='#B4C3DA'; ctx.fillText('REJECT',REJ-14,142);
    ctx.fillStyle='#16213B'; rr(REJ-28,150,26,16,4); ctx.fill(); ctx.strokeStyle='rgba(255,255,255,0.18)'; ctx.stroke();
    if(puff>0){ctx.strokeStyle='rgba(244,247,251,'+(puff/0.25)+')'; for(var p=0;p<3;p++){ctx.beginPath(); ctx.moveTo(REJ-2,170+p*8); ctx.lineTo(REJ+8+p*3,176+p*8); ctx.stroke();}}
    // conveyor
    ctx.fillStyle='#24345C'; rr(6,BELT,548,10,5); ctx.fill();
    ctx.strokeStyle='rgba(84,169,220,0.55)'; ctx.setLineDash([6,8]); ctx.lineDashOffset=-bp%14; ctx.beginPath(); ctx.moveTo(12,BELT+5); ctx.lineTo(548,BELT+5); ctx.stroke(); ctx.setLineDash([]);
    ctx.fillStyle='#1A2540'; [40,160,280,400].forEach(function(x){ctx.fillRect(x,BELT+10,6,52);});
    bottles.forEach(function(b){if(!b.falling) bottle(b);});
    ctx.fillStyle='rgba(180,67,74,0.16)'; ctx.strokeStyle='rgba(220,110,115,0.7)'; ctx.lineWidth=1.4; ctx.beginPath(); ctx.moveTo(468,244); ctx.lineTo(474,294); ctx.lineTo(546,294); ctx.lineTo(552,244); ctx.stroke(); ctx.fill(); ctx.lineWidth=1;
    ctx.fillStyle='rgba(230,140,145,0.9)'; ctx.fillText('REJECT BIN',510,284);
    bottles.forEach(function(b){if(b.falling) bottle(b);});
    if(tag&&tag.life>0){ctx.globalAlpha=Math.min(1,tag.life/0.25); ctx.fillStyle=tag.ok?'#3DDC97':'#F26D6D'; var tw=tag.ok?44:84; rr(VIS-tw/2,118,tw,18,9); ctx.fill(); ctx.fillStyle='#0B111E'; ctx.font='400 11px VT323, monospace, sans-serif'; ctx.fillText(tag.text,VIS,130.5); ctx.globalAlpha=1;}
  }
  function step(dt){
    t+=dt; flash=Math.max(0,flash-dt); puff=Math.max(0,puff-dt); ink=Math.max(0,ink-dt); if(tag) tag.life-=dt;
    if(!running) return;
    bp+=v*dt; if(C.d>0.85) ca+=dt*16; actuators(dt); la+=dt*(inWin(LAB-12,LAB+12)?10:0.6);
    travelled+=v*dt;
    if(travelled>=SP){travelled-=SP; var f=queued||(Math.random()<0.05?['fill','cap','label','code'][Math.floor(Math.random()*4)]:null); queued=null;
      bottles.push({x:-20,y:BELT,fill:0,target:f==='fill'?0.5:0.92,fault:f,capped:false,labelled:false,coded:false,c:0,l:0,d:0,i:0,bad:null,falling:false,vy:0,rot:0});}
    for(var i=bottles.length-1;i>=0;i--){var b=bottles[i];
      if(b.falling){b.vy+=700*dt; b.y+=b.vy*dt; b.x+=v*0.25*dt; b.rot+=dt*2.4; if(b.y>BELT+66){bottles.splice(i,1); rej++; sRej.textContent=rej;} continue;}
      b.x+=v*dt;
      if(b.x>FILL+22) b.fd=1;
      if(b.x>CAP+16) b.c=1;
      if(b.x>=LAB+12&&!b.l){b.l=1; b.labelled=b.fault!=='label';}
      if(b.x>=CODE+6&&!b.d){b.d=1; if(b.labelled&&b.fault!=='code'){b.coded=true; ink=0.12;}}
      if(b.x>=VIS&&!b.i){b.i=1; flash=0.25; b.bad=b.fill<0.85?'fill':(!b.capped?'cap':(!b.labelled?'label':(!b.coded?'code':null)));
        tag={ok:!b.bad,text:b.bad?NAMES[b.bad].toUpperCase():'PASS',life:0.7};
        if(b.bad) setAlarm('Vision reject: '+NAMES[b.bad].toLowerCase(),'bad');}
      if(b.bad&&b.x>=REJ&&!b.falling){b.falling=true; puff=0.25;}
      if(b.x>590){bottles.splice(i,1); good++; sGood.textContent=good;}
    }
    sBpm.textContent=Math.round(v/SP*60);
  }
  runBtn.addEventListener('click',function(){setRun(!running);});
  el('simSpeed').addEventListener('input',function(e){v=+e.target.value; sBpm.textContent=Math.round(v/SP*60);});
  document.querySelectorAll('#sim [data-fault]').forEach(function(btn){btn.addEventListener('click',function(){queued=btn.getAttribute('data-fault'); if(!running) setRun(true); setAlarm('Fault queued: '+NAMES[queued].toLowerCase()+' on the next bottle','warn');});});
  // keyboard: S stops/starts the line, 1-4 inject a fault (only while focus is inside the panel)
  var simEl=el('sim'), FK=['fill','cap','label','code'];
  if(simEl){ if(!simEl.hasAttribute('tabindex')) simEl.setAttribute('tabindex','0');
    simEl.addEventListener('keydown',function(e){ if(e.target.tagName==='INPUT'||e.metaKey||e.ctrlKey||e.altKey) return;
      var k=e.key.toLowerCase();
      if(k==='s'){ e.preventDefault(); runBtn.click(); }
      else if(k>='1'&&k<='4'){ e.preventDefault(); var b=simEl.querySelector('[data-fault="'+FK[+k-1]+'"]'); if(b){ b.click(); b.classList.add('kp'); setTimeout(function(){b.classList.remove('kp');},160);} }
    });
  }
  if('IntersectionObserver' in window) new IntersectionObserver(function(es){visible=es[0].isIntersecting;}).observe(cv);
  var r0=running; running=true; for(var s=0;s<200;s++) step(1/30); running=r0;
  good=0; rej=0; sGood.textContent=0; sRej.textContent=0; tag=null; setRun(running);
  window.addEventListener('resize',size); size();
  var last=performance.now();
  function loop(now){var dt=Math.min(0.05,(now-last)/1000); last=now; if(visible){step(dt); draw();} requestAnimationFrame(loop);}
  requestAnimationFrame(loop);
})();
