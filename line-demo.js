(function(){
  var cv=document.getElementById('simCanvas'); if(!cv||!cv.getContext) return;
  var ctx=cv.getContext('2d'), W=560, H=300, BELT=212, SP=62;
  var FILL=88, CAP=172, LAB=256, CODE=336, VIS=414, REJ=490;
  var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var bp=0, ca=0, la=0, running=!reduce, visible=true, v=140, bottles=[], travelled=SP, queued=null, t=0, good=0, rej=0, flash=0, puff=0, ink=0, tag=null;
  var el=function(id){return document.getElementById(id);};
  var sGood=el('sGood'), sRej=el('sRej'), sBpm=el('sBpm'), alarm=el('simAlarm'), runBtn=el('simRun'), state=el('simState');
  var NAMES={fill:'Low fill',cap:'Missing cap',label:'No label',code:'No date code'};
  var FONT='600 9.5px Inter, system-ui, sans-serif';
  function rr(x,y,w,h,r){ctx.beginPath();ctx.moveTo(x+r,y);ctx.arcTo(x+w,y,x+w,y+h,r);ctx.arcTo(x+w,y+h,x,y+h,r);ctx.arcTo(x,y+h,x,y,r);ctx.arcTo(x,y,x+w,y,r);ctx.closePath();}
  function size(){var r=window.devicePixelRatio||1, w=cv.clientWidth||W; cv.width=Math.round(w*r); cv.height=Math.round(w*H/W*r); ctx.setTransform(cv.width/W,0,0,cv.height/H,0,0); draw();}
  function setAlarm(txt,cls){alarm.textContent=txt; alarm.className='alarm'+(cls?' '+cls:'');}
  function setRun(on){running=on; runBtn.textContent=on?'Stop line':'Start line'; runBtn.classList.toggle('stopped',!on); state.classList.toggle('off',!on); state.innerHTML=on?'<i class="dot"></i>Running':'<i class="dot off"></i>Stopped'; setAlarm(on?'All stations OK':'Line stopped. Press start to run.', on?'':'warn');}
  function inWin(a,b){for(var i=0;i<bottles.length;i++){var o=bottles[i]; if(!o.falling&&o.x>=a&&o.x<=b) return o;} return null;}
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
    // FILLER: nozzle carriage follows the bottle and dips into the neck
    var fb=inWin(FILL-24,FILL+24); housing(FILL,'FILLER',!!fb);
    var nx=fb?fb.x:FILL, tip=fb?BELT-44:BELT-70;
    ctx.fillStyle='#2A3A60'; ctx.fillRect(FILL-26,104,52,5);
    ctx.fillStyle='#8FA3C2'; ctx.fillRect(nx-5,109,10,8); ctx.fillRect(nx-2,117,4,tip-117);
    if(fb&&fb.fill<fb.target){ctx.fillStyle='#F2A33A'; var top=tip, bot=BELT-2-34*fb.fill; if(bot>top) ctx.fillRect(nx-1,top,2,bot-top);}
    // CAPPER: chuck follows the bottle, holding the cap until it's screwed on
    var cb=inWin(CAP-18,CAP+18); housing(CAP,'CAPPER',!!cb);
    var cx=cb?cb.x:CAP, cy=cb?BELT-62:BELT-80;
    ctx.fillStyle='#2A3A60'; ctx.fillRect(CAP-20,104,40,5);
    ctx.fillStyle='#8FA3C2'; ctx.fillRect(cx-3,109,6,cy-109); ctx.fillRect(cx-8,cy,16,8);
    if(cb){ if(!cb.capped&&cb.fault!=='cap'){ctx.fillStyle='#3D92D2'; ctx.fillRect(cx-5.5,cy+8,11,6);}
      ctx.strokeStyle='rgba(84,169,220,0.9)'; ctx.lineWidth=1.2; ctx.beginPath(); ctx.arc(cx,cy+4,12,ca,ca+2); ctx.stroke(); }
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
    if(tag&&tag.life>0){ctx.globalAlpha=Math.min(1,tag.life/0.25); ctx.fillStyle=tag.ok?'#3DDC97':'#F26D6D'; var tw=tag.ok?44:84; rr(VIS-tw/2,118,tw,18,9); ctx.fill(); ctx.fillStyle='#0B111E'; ctx.font='700 9.5px Inter, system-ui, sans-serif'; ctx.fillText(tag.text,VIS,130.5); ctx.globalAlpha=1;}
  }
  function step(dt){
    t+=dt; flash=Math.max(0,flash-dt); puff=Math.max(0,puff-dt); ink=Math.max(0,ink-dt); if(tag) tag.life-=dt;
    if(!running) return;
    bp+=v*dt; ca+=dt*14; la+=dt*(inWin(LAB-12,LAB+12)?10:0.6);
    travelled+=v*dt;
    if(travelled>=SP){travelled-=SP; var f=queued||(Math.random()<0.05?['fill','cap','label','code'][Math.floor(Math.random()*4)]:null); queued=null;
      bottles.push({x:-20,y:BELT,fill:0,target:f==='fill'?0.5:0.92,fault:f,capped:false,labelled:false,coded:false,c:0,l:0,d:0,i:0,bad:null,falling:false,vy:0,rot:0});}
    for(var i=bottles.length-1;i>=0;i--){var b=bottles[i];
      if(b.falling){b.vy+=700*dt; b.y+=b.vy*dt; b.x+=v*0.25*dt; b.rot+=dt*2.4; if(b.y>BELT+66){bottles.splice(i,1); rej++; sRej.textContent=rej;} continue;}
      b.x+=v*dt;
      if(b.x>FILL-24&&b.x<FILL+24) b.fill=Math.min(b.target,Math.max(b.fill,0.92*(b.x-(FILL-24))/44));
      if(b.x>=CAP+8&&!b.c){b.c=1; b.capped=b.fault!=='cap';}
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
  if('IntersectionObserver' in window) new IntersectionObserver(function(es){visible=es[0].isIntersecting;}).observe(cv);
  var r0=running; running=true; for(var s=0;s<200;s++) step(1/30); running=r0;
  good=0; rej=0; sGood.textContent=0; sRej.textContent=0; tag=null; setRun(running);
  window.addEventListener('resize',size); size();
  var last=performance.now();
  function loop(now){var dt=Math.min(0.05,(now-last)/1000); last=now; if(visible){step(dt); draw();} requestAnimationFrame(loop);}
  requestAnimationFrame(loop);
})();
