"""Builds index.html and 404.html (landing page). Usage: python3 tools/build_landing.py <repo_dir>
Video list comes from tools/latest.json (updated daily by tools/update_latest.py)."""
import sys, html as H
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
VIDEOS = [(v["id"], v["title"]) for v in json.load(open(os.path.join(HERE, "latest.json")))]
cards = "\n".join(f'''<a class="vid" href="https://www.youtube.com/watch?v={v}"><img loading="lazy" src="https://i.ytimg.com/vi/{v}/mqdefault.jpg" alt=""><span>{H.escape(t)}</span></a>''' for v,t in VIDEOS)
page = r'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>SucabaQuiz · Trivia quizzes on YouTube</title>
<meta name="description" content="SucabaQuiz makes trivia quizzes on YouTube: general knowledge, history, geography, science, Christmas and true-or-false quizzes. Free score cards for every quiz.">
<meta name="theme-color" content="#120d22">
<meta property="og:title" content="SucabaQuiz · Trivia quizzes on YouTube">
<meta property="og:image" content="https://sucabaquiz.com/assets/logo-sticker.png">
<link rel="icon" href="/assets/logo.png">
<style>
@font-face{font-family:Lilita;src:url(/assets/fonts/LilitaOne-Regular.ttf) format("truetype");font-display:swap}
@font-face{font-family:Nunito;src:url(/assets/fonts/Nunito-Variable.ttf) format("truetype");font-weight:200 1000;font-display:swap}
:root{--teal:#12B5A6;--orange:#FF7A1A;--magenta:#D63384;--blue:#3A6FF7;--purple:#8A4FFF;--coral:#EF4F4A;--yellow:#FFD23F;--cream:#FFF6E3;--brown:#2B1A10}
*{box-sizing:border-box;margin:0;padding:0}
html,body{min-height:100%}
body{font-family:Nunito,system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;background:#120d22;color:#f6f2ff;overflow-x:hidden;-webkit-font-smoothing:antialiased}
.glow{position:fixed;inset:-20%;z-index:0;filter:blur(90px);opacity:.5;pointer-events:none}
.glow i{position:absolute;width:44vmax;height:44vmax;border-radius:50%;animation:drift 24s ease-in-out infinite alternate}
.glow i:nth-child(1){background:var(--orange);left:-6%;top:-4%}
.glow i:nth-child(2){background:var(--purple);right:-8%;top:18%;animation-duration:29s;animation-delay:-7s}
.glow i:nth-child(3){background:var(--teal);left:22%;bottom:-18%;animation-duration:33s;animation-delay:-13s}
.glow i:nth-child(4){background:var(--magenta);right:15%;bottom:-25%;width:30vmax;height:30vmax;animation-duration:26s;animation-delay:-3s}
@keyframes drift{0%{transform:translate(0,0) scale(1)}50%{transform:translate(8vmax,6vmax) scale(1.15)}100%{transform:translate(-6vmax,10vmax) scale(.9)}}
#abacus{position:fixed;inset:0;width:100%;height:100%;z-index:1;pointer-events:none;opacity:.6}
main{position:relative;z-index:2;display:flex;flex-direction:column;align-items:center;text-align:center;padding:52px 20px 34px;max-width:1100px;margin:0 auto}
.logo{width:150px;height:auto;filter:drop-shadow(0 12px 32px rgba(255,140,40,.45));animation:float 5s ease-in-out infinite}
@keyframes float{50%{transform:translateY(-10px) rotate(-2deg)}}
h1{margin-top:22px;font-family:Lilita,Nunito,sans-serif;font-weight:400;font-size:clamp(44px,9.5vw,92px);line-height:1;letter-spacing:.005em;text-shadow:0 4px 0 var(--brown),0 10px 30px rgba(0,0,0,.4)}
h1 .g{display:block;background:linear-gradient(90deg,var(--yellow),var(--orange),var(--magenta),var(--purple),var(--teal),var(--yellow));background-size:300% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;animation:shine 8s linear infinite;text-shadow:none;filter:drop-shadow(0 4px 0 var(--brown))}
@keyframes shine{to{background-position:300% 0}}
.lead{margin-top:18px;font-size:clamp(17px,4vw,21px);line-height:1.45;color:#ddd6f7;max-width:560px}
.bars{margin-top:26px;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;width:100%;max-width:620px}
.bar{display:flex;align-items:center;height:54px;border-radius:16px;background:var(--yellow);border:4px solid #fff;overflow:hidden;color:var(--brown);font-family:Lilita,Nunito,sans-serif;font-size:clamp(16px,3.8vw,21px);box-shadow:0 6px 0 rgba(43,26,16,.55);opacity:0;transform:translateY(14px) scale(.96);animation:in .6s cubic-bezier(.2,.8,.2,1) forwards}
.bar b{flex:none;width:46px;height:100%;display:grid;place-items:center;background:var(--brown);color:var(--yellow);font-weight:400}
.bar span{flex:1;padding:0 10px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.bar.hit{animation:in .6s cubic-bezier(.2,.8,.2,1) forwards,hit 9s 2.5s ease-in-out infinite}
@keyframes hit{0%,8%,100%{background:var(--yellow)}2%,6%{background:#7ED957}}
.btns{margin-top:34px;display:flex;flex-wrap:wrap;gap:14px;justify-content:center;width:100%;max-width:620px}
.btn{flex:1 1 240px;display:flex;align-items:center;justify-content:center;gap:10px;padding:17px 22px;border-radius:999px;font-weight:800;font-size:18px;text-decoration:none;transition:transform .2s,box-shadow .2s,background .2s}
.btn:hover{transform:translateY(-3px)}
.yt{background:linear-gradient(135deg,#ff4d2e,#ff2d6f);color:#fff;box-shadow:0 12px 34px rgba(255,60,80,.45)}
.sub{background:rgba(255,255,255,.08);color:#fff;border:1px solid rgba(255,255,255,.24);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px)}
.sub:hover{background:rgba(255,255,255,.16)}
h2{margin-top:58px;font-family:Lilita,Nunito,sans-serif;font-weight:400;font-size:clamp(26px,5vw,34px);letter-spacing:.01em}
.vids{margin-top:18px;width:100%;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.vid{display:block;text-decoration:none;color:#fff;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12);border-radius:18px;overflow:hidden;text-align:left;transition:transform .25s,box-shadow .25s,border-color .25s}
.vid:hover{transform:translateY(-4px) rotate(-.4deg);box-shadow:0 16px 36px rgba(0,0,0,.4);border-color:rgba(255,210,63,.6)}
.vid img{display:block;width:100%;aspect-ratio:16/9;object-fit:cover;background:#221a3a}
.vid span{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;padding:11px 14px 0;margin-bottom:13px;font-weight:800;font-size:15px;line-height:1.3}
.all{margin-top:16px;color:var(--yellow);font-weight:800;text-decoration:none}
.glass{position:relative;margin-top:50px;max-width:620px;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12);border-radius:22px;padding:18px 22px;backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);display:flex;gap:16px;align-items:center;text-align:left}
.glass p{font-size:15px;line-height:1.5;color:#d4cdf0}.glass b{color:#fff}
.qr{flex:none;width:50px;height:50px;border-radius:14px;background:linear-gradient(135deg,var(--yellow),var(--orange));display:grid;place-items:center;font-size:26px;box-shadow:0 6px 0 rgba(43,26,16,.5)}
.miss{margin-bottom:24px;padding:10px 18px;border-radius:999px;background:rgba(255,122,26,.16);border:1px solid rgba(255,122,26,.5);font-size:15px;color:#ffd3a8}
footer{margin-top:34px;font-size:13px;color:#958cbd}
.in{opacity:0;transform:translateY(18px);animation:in .9s cubic-bezier(.2,.7,.2,1) forwards}
@keyframes in{to{opacity:1;transform:none}}
@media (max-width:760px){.vids{grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}.vid span{font-size:13.5px;padding:9px 11px 11px}}
@media (max-width:560px){.bars{grid-template-columns:1fr;max-width:380px}.bar{height:50px}}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}.in,.bar{opacity:1;transform:none}}
</style></head><body>
<div class="glow"><i></i><i></i><i></i><i></i></div>
<canvas id="abacus" aria-hidden="true"></canvas>
<main>
MISS
<img class="logo in" src="/assets/logo-sticker.png" alt="SucabaQuiz">
<h1 class="in" style="animation-delay:.15s">How much do <span class="g">you really know?</span></h1>
<p class="lead in" style="animation-delay:.3s">Trivia quizzes on YouTube. Pick an answer before the beads run out, then see if you got it right.</p>
<div class="bars">
 <div class="bar" style="animation-delay:.45s"><b>A</b><span>General knowledge</span></div>
 <div class="bar hit" style="animation-delay:.55s"><b>B</b><span>History &amp; geography</span></div>
 <div class="bar" style="animation-delay:.65s"><b>C</b><span>Science</span></div>
 <div class="bar" style="animation-delay:.75s"><b>D</b><span>True or false</span></div>
</div>
<div class="btns in" style="animation-delay:.9s">
 <a class="btn yt" href="https://www.youtube.com/@SucabaQuiz/videos">&#9654;&ensp;Watch the quizzes</a>
 <a class="btn sub" href="https://www.youtube.com/@SucabaQuiz?sub_confirmation=1">&#128276;&ensp;Subscribe</a>
</div>
<h2 class="in" style="animation-delay:1s">Latest quizzes</h2>
<div class="vids in" style="animation-delay:1.1s">
CARDS
</div>
<a class="all in" style="animation-delay:1.2s" href="https://www.youtube.com/@SucabaQuiz/videos">See all quizzes &rarr;</a>
<div class="glass in" style="animation-delay:1.3s"><div class="qr">&#128241;</div>
 <p><b>Playing along?</b> Scan the QR code in the video to open a free score card for that quiz. No sign-up, no ads. Your score stays on your phone.</p></div>
<footer>New quizzes added regularly &middot; &copy; SucabaQuiz</footer>
</main>
<script>
(function(){
 var cv=document.getElementById("abacus"),cx=cv.getContext("2d");
 var COLS=["#12B5A6","#FF7A1A","#D63384","#3A6FF7","#8A4FFF","#EF4F4A","#FFD23F","#2BD45B"];
 var reduce=window.matchMedia&&matchMedia("(prefers-reduced-motion: reduce)").matches;
 var W,H,DPR,R,rods=[],sprites={};
 function shade(h,f){var n=parseInt(h.slice(1),16),r=n>>16,g=n>>8&255,b=n&255;
  if(f<0){r*=1+f;g*=1+f;b*=1+f}else{r+=(255-r)*f;g+=(255-g)*f;b+=(255-b)*f}
  return "rgb("+(r|0)+","+(g|0)+","+(b|0)+")"}
 function sprite(c){ // pre-rendered glossy bead
  var k=c+R; if(sprites[k])return sprites[k];
  var s=Math.ceil(R*2.6*DPR),o=document.createElement("canvas");o.width=o.height=s;var g=o.getContext("2d"),m=s/2,r=R*DPR;
  g.shadowColor=c;g.shadowBlur=r*.9;
  var gr=g.createRadialGradient(m-r*.35,m-r*.4,r*.08,m,m,r);
  gr.addColorStop(0,"#fff");gr.addColorStop(.18,shade(c,.35));gr.addColorStop(.6,c);gr.addColorStop(1,shade(c,-.45));
  g.fillStyle=gr;g.beginPath();g.ellipse(m,m,r,r*.86,0,0,6.283);g.fill();
  g.shadowBlur=0;g.fillStyle="rgba(255,255,255,.55)";g.beginPath();g.ellipse(m-r*.32,m-r*.38,r*.28,r*.16,-.5,0,6.283);g.fill();
  return sprites[k]=o}
 function build(){
  DPR=Math.min(window.devicePixelRatio||1,2);W=innerWidth;H=innerHeight;cv.width=W*DPR;cv.height=H*DPR;
  R=Math.max(10,Math.min(16,W/64));sprites={};rods=[];
  var n=H>W?10:7,gap=H/(n+1);
  for(var k=0;k<n;k++){var y=gap*(k+1),m=3+((Math.random()*3)|0),bs=[];
   for(var j=0;j<m;j++)bs.push({x:R+j*2*R,v:0,c:COLS[(k*3+j)%COLS.length],sq:0});
   if(Math.random()<.5)bs.forEach(function(b,i){b.x=W-R-(m-1-i)*2*R});
   rods.push({y:y,b:bs,t:Math.random()*2.5});}
 }
 function flick(rod){ // push the bead at one end of the group across the rod
  var bs=rod.b,left=bs[0].x<W-bs[bs.length-1].x;
  var sp=(W*(.9+Math.random()*.9));
  if(left){var cnt=1+((Math.random()*Math.min(3,bs.length))|0);for(var i=0;i<cnt;i++)bs[bs.length-1-i].v+=sp*(1-i*.08);}
  else{var cnt2=1+((Math.random()*Math.min(3,bs.length))|0);for(var i2=0;i2<cnt2;i2++)bs[i2].v-=sp*(1-i2*.08);}
 }
 function step(dt){
  rods.forEach(function(rod){
   rod.t-=dt;if(rod.t<=0){flick(rod);rod.t=2.2+Math.random()*4.5}
   var bs=rod.b,i;
   for(i=0;i<bs.length;i++){var b=bs[i];b.v*=Math.pow(.55,dt);b.x+=b.v*dt;b.sq*=Math.pow(.002,dt);
    if(b.x<R){b.x=R;if(b.v<0){b.sq=Math.min(.35,-b.v/W*.5);b.v=-b.v*.55}}
    if(b.x>W-R){b.x=W-R;if(b.v>0){b.sq=Math.min(.35,b.v/W*.5);b.v=-b.v*.55}}}
   for(var it=0;it<3;it++)for(i=0;i<bs.length-1;i++){var a=bs[i],c=bs[i+1],ov=a.x+2*R-c.x;
    if(ov>0){a.x-=ov/2;c.x+=ov/2;var rel=a.v-c.v;
     if(rel>0){var e=.85,va=a.v,vc=c.v;a.v=(va+vc)/2-(va-vc)/2*e;c.v=(va+vc)/2+(va-vc)/2*e;var q=Math.min(.3,rel/W*.45);a.sq=Math.max(a.sq,q);c.sq=Math.max(c.sq,q)}}}
  });
 }
 function draw(){
  cx.setTransform(DPR,0,0,DPR,0,0);cx.clearRect(0,0,W,H);
  rods.forEach(function(rod){
   var g=cx.createLinearGradient(0,0,W,0);g.addColorStop(0,"rgba(255,255,255,0)");g.addColorStop(.1,"rgba(255,255,255,.17)");g.addColorStop(.9,"rgba(255,255,255,.17)");g.addColorStop(1,"rgba(255,255,255,0)");
   cx.fillStyle=g;cx.fillRect(0,rod.y-1.5,W,3);
   rod.b.forEach(function(b){var s=sprite(b.c),w=s.width/DPR,sx=1-b.sq,sy=1+b.sq*.6;
    cx.save();cx.translate(b.x,rod.y);cx.scale(sx,sy);cx.drawImage(s,-w/2,-w/2,w,w);cx.restore();});
  });
 }
 var last=0;
 function loop(t){var dt=Math.min(.033,(t-last)/1000||0);last=t;for(var i=0;i<2;i++)step(dt/2);draw();requestAnimationFrame(loop)}
 build();addEventListener("resize",function(){clearTimeout(window.__rz);window.__rz=setTimeout(build,200)});
 if(reduce){draw()}else{requestAnimationFrame(loop)}
 // tap anywhere on empty space: flick the nearest rod
 addEventListener("pointerdown",function(e){if(e.target.closest("a"))return;var best=null,d=1e9;rods.forEach(function(r){var dd=Math.abs(r.y-e.clientY);if(dd<d){d=dd;best=r}});if(best&&d<60)flick(best)});
})();
</script>
</body></html>
'''.replace('CARDS', cards)
d = sys.argv[1]
open(d+'/index.html','w').write(page.replace('MISS\n',''))
open(d+'/404.html','w').write(page.replace('MISS','<div class="miss in">This page does not exist. Check the link in the video description.</div>'))
