# Лесной край — выживалка с сохранением миров. Открой в Thonny и нажми F5. Нужен интернет (библиотека three.js).
import html
import http.server
import json
import os
import random
import socket
import threading
import time
import sqlite3
import uuid
import webbrowser
from http.cookies import SimpleCookie
from urllib.parse import parse_qs, urlparse

HTML = r"""<!doctype html><html lang="ru"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover"><title>Лесной край</title>
<style>
body{margin:0;overflow:hidden;font:bold 14px Verdana,sans-serif;color:#fff;user-select:none;text-shadow:1px 1px #000}
canvas{display:block}.a{position:fixed}
#cross{left:50%;top:50%;transform:translate(-50%,-50%);font-size:26px;pointer-events:none}
#hot{bottom:8px;left:50%;transform:translateX(-50%);display:flex}
#stat{bottom:66px;left:50%;transform:translateX(-50%);white-space:nowrap;font-size:16px}
.s{width:44px;height:44px;background:#8b8b8b;border:3px solid;border-color:#444 #ddd #ddd #444;position:relative;cursor:pointer}
.s img{width:36px;height:36px;margin:4px;image-rendering:pixelated}
.s b{position:absolute;right:2px;bottom:0;font-size:12px}
.sel{border-color:#fff;background:#aaa}
.win{left:50%;top:50%;transform:translate(-50%,-50%);color:#333;text-shadow:none;background:#c6c6c6;border:4px solid;border-color:#fff #555 #555 #fff;padding:14px;display:none;max-height:90vh;overflow:auto;gap:16px}
.s b{color:#fff;text-shadow:1px 1px #000}
#book{width:200px;display:flex;flex-wrap:wrap;align-content:flex-start}
#inv,#bot,#chest{display:grid;grid-template-columns:repeat(9,50px)}
#cur{width:36px;pointer-events:none;z-index:5;image-rendering:pixelated}
#menu{inset:0;background:#000a;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;z-index:6;text-align:center;white-space:pre-line}
.row{display:flex;flex-wrap:wrap;align-items:center;margin:8px 0}
#grid{display:grid;gap:0}
button{font:inherit;margin:2px;padding:5px 8px;cursor:pointer}
#hand{display:none;right:8%;bottom:-20px;width:190px;image-rendering:pixelated;pointer-events:none;transform-origin:100% 100%}
button{background:#8b8b8b;color:#fff;border:3px solid;border-color:#ddd #444 #444 #ddd;text-shadow:1px 1px #000}button:hover{background:#7f8fc0}
#hot .s:hover{border-color:#fff}#hot .s{background:#0007;border-color:#999}#hot .sel{border-color:#fff;transform:scale(1.12);z-index:1}
#msg{left:10px;top:10px;white-space:pre-line}
#tip{display:none;background:#100018f2;border:2px solid #7b4dff;box-shadow:0 0 14px #7b4dff;border-radius:4px;padding:8px 10px;z-index:5;pointer-events:none;white-space:nowrap}
.tn,.td{text-shadow:0 0 6px currentColor,0 0 12px currentColor}.tn{font-size:16px}.td{color:#ff6b6b}.ti{color:#bbb;font-size:12px}
.s:hover{box-shadow:0 0 10px 3px #ffe66b;border-color:#fff;z-index:2}
#iname{text-align:center;white-space:nowrap}
#lobby{background:#000b;border:3px solid #777;padding:12px 20px;min-width:290px}
#nick{font:inherit;padding:6px;width:180px;text-align:center}#play{font-size:20px;padding:10px 34px;background:#3c8c3c}
#bar{left:50%;top:54%;height:6px;background:#fff;transform:translateX(-50%)}
.dev-btn{padding:8px 18px;font-size:15px;border-radius:6px}
.dev-btn.active{background:#3c8c3c;border-color:#fff}
#mctrl{display:none;position:fixed;inset:0;pointer-events:none;z-index:4}
.mbtn{position:fixed;pointer-events:auto;background:rgba(0,0,0,.45);border:2px solid rgba(255,255,255,.65);color:#fff;border-radius:12px;font:bold 20px Verdana,sans-serif;display:flex;align-items:center;justify-content:center;touch-action:none;user-select:none;-webkit-user-select:none}
.mbtn:active{background:rgba(255,255,255,.35)}
#fsBtn{position:fixed;top:10px;right:160px;z-index:7;padding:6px 10px;font-size:13px;border-radius:6px;background:#0008}
</style>
<body><div class="a" id="cross">+</div><div class="a" id="bar"></div><img class="a" id="hand"><div class="a" id="msg"></div><div class="a" id="hurt" style="inset:0;background:#c00;opacity:0;pointer-events:none"></div>
<div class="a" id="stat"></div><div class="a" id="iname" style="bottom:112px;left:50%;transform:translateX(-50%)"></div><div class="a" id="hot"></div>
<div class="a win" id="win"><div id="left"><b>Книга рецептов</b><div id="book"></div><small>Клик — разложить, Shift+клик — максимум</small></div>
<div><div id="title"></div><div class="row" id="armor"></div><div class="row" id="craft"><div id="grid"></div>&nbsp; ➜ &nbsp;<div class="s" id="out"></div></div><div id="chest"></div><br><div id="inv"></div><br><div id="bot"></div></div></div>
<img class="a" id="cur"><div class="a" id="tip"></div><div class="a" id="aim" style="left:50%;top:44%;transform:translateX(-50%)"></div><div class="a" id="online" style="right:10px;top:10px"></div>
<button id="fsBtn" title="На весь экран">⛶ Весь экран</button>
<div id="mctrl"><div class="mbtn" id="mW" style="left:72px;bottom:146px;width:58px;height:58px">▲</div><div class="mbtn" id="mS" style="left:72px;bottom:22px;width:58px;height:58px">▼</div><div class="mbtn" id="mA" style="left:10px;bottom:84px;width:58px;height:58px">◀</div><div class="mbtn" id="mD" style="left:134px;bottom:84px;width:58px;height:58px">▶</div><div class="mbtn" id="mJmp" style="right:18px;bottom:92px;width:68px;height:68px;border-radius:50%;font-size:14px">Прыг</div><div class="mbtn" id="mBrk" style="right:96px;bottom:92px;width:66px;height:66px;border-radius:50%;font-size:13px">Лом</div><div class="mbtn" id="mPut" style="right:96px;bottom:18px;width:66px;height:66px;border-radius:50%;font-size:13px">Став</div><div class="mbtn" id="mInv" style="right:18px;bottom:18px;width:66px;height:66px;border-radius:50%;font-size:13px">Инв</div><div class="mbtn" id="mSnk" style="left:10px;bottom:22px;width:54px;height:54px;font-size:12px">Прис</div></div>
<div class="a" id="menu"><h2>Лесной край — игра по сети</h2><div id="lobby"><div>Один общий мир. Прогресс сохраняется.</div><div>Твой ник: <input id="nick" maxlength="16" placeholder="Игрок"></div><div style="margin:8px 0">Ты с телефона или с компа?<br><button id="devPC" class="dev-btn active" type="button">💻 С компа</button> <button id="devMob" class="dev-btn" type="button">📱 С телефона</button></div><div id="who">Подключение…</div></div><div>Обзор (FOV): <button id="f0">−</button> <span id="fv">75</span> <button id="f1">+</button></div>
<div>Чувствительность мыши: <button id="s0">−</button> <span id="sv">100</span>% <button id="s1">+</button></div>
<button id="play">Играть по сети</button>
WASD — ходить, дважды W — бег, пробел — прыжок, Shift — присесть
ЛКМ — ломать и бить, ПКМ — ставить и открыть верстак
Q — выбросить (с Shift всю стопку), E — инвентарь и броня, 1–9 и колесо — слот, Esc — пауза
Есть: держи ПКМ. Надеть броню: ПКМ. Спать (ночью): ПКМ по кровати</div>
<script>onerror=(m,s,l)=>{const d=document.createElement("pre");d.style.cssText="position:fixed;top:0;left:0;right:0;background:#800;color:#fff;padding:10px;white-space:pre-wrap;z-index:9";d.textContent="Ошибка: "+m+" (строка "+l+")";document.body.append(d)}</script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
<script>if(!window.THREE)onerror("не загрузилась библиотека three.js, проверь интернет",0,0)</script>
<script>
const $=id=>document.getElementById(id),T=THREE,WORLD=/*WORLD*/null,SAVE=WORLD&&WORLD.data;
const TAB_ID=(()=>{const u=new URL(location.href);let t=u.searchParams.get('tab');if(!t||!/^[a-zA-Z0-9_-]{4,24}$/.test(t)){t=Math.random().toString(36).slice(2,10)+Math.random().toString(36).slice(2,6);u.searchParams.set('tab',t);history.replaceState(null,'',u.toString())}return t})();
let seedN=WORLD?WORLD.seed:1;const R=()=>{seedN=seedN+0x6D2B79F5|0;let t=Math.imul(seedN^seedN>>>15,1|seedN);t^=t+Math.imul(t^t>>>7,61|t);return((t^t>>>14)>>>0)/4294967296};
const EDITS=SAVE&&SAVE.edits||{};
function cv(w,h,f){const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'));return c}
function noise(g,x,col,v,w=16,h=16){for(let i=0;i<w;i++)for(let j=0;j<h;j++){const k=1+(R()-.5)*v;g.fillStyle=`rgb(${col.map(c=>c*k|0)})`;g.fillRect(x+i,j,1,1)}}
function tex(c){const t=new T.CanvasTexture(c);t.magFilter=t.minFilter=T.NearestFilter;return t}
const GR=[88,160,52],DI=[134,96,62],ST=[128,128,128],WD=[104,76,44],PL=[180,140,84];
const atlas=cv(480,16,g=>{[GR,DI,DI,ST,WD,PL,[48,112,38],PL,ST,ST,PL,PL].forEach((c,i)=>noise(g,i*16,c,i==6?.7:.25));
for(let i=0;i<16;i++){noise(g,16+i,GR,.3,1,3+R()*3|0);g.fillStyle='#4a331d';if(i%4==1)g.fillRect(64+i,0,1,16);g.fillStyle='#6d5230';if(i%4==0){g.fillRect(112,i,16,1)}}
g.strokeStyle='#6b4c2a';for(let r=2;r<8;r+=2)g.strokeRect(80+r,r,16-2*r,16-2*r);
for(const [x,c] of [[128,'#222'],[144,'#e0a070']]){g.fillStyle=c;for(let i=0;i<9;i++)g.fillRect(x+1+R()*12|0,1+R()*12|0,3,2)}
g.fillStyle='#4a2f18';g.fillRect(160,0,16,2);g.fillRect(167,0,2,16);g.fillRect(160,7,16,2);g.fillRect(178,3,4,9);g.fillRect(185,4,5,4)});
function detail(g){const d=(x,y,w,h,c)=>{g.fillStyle=c;g.fillRect(x,y,w,h)},r=n=>R()*n|0;
for(const t of [3,8,9]){for(let i=0;i<9;i++){const x=t*16+r(12),y=r(14);d(x,y,3+r(3),1,'#5e5e5e');d(x,y+1,3,1,'#a6a6a6')}}
for(const t of [8,9])for(let i=0;i<6;i++)d(t*16+1+r(12),1+r(12),3,2,t==8?'#181818':'#e3a677');
for(let i=0;i<60;i++)d(r(16),r(15),1,2,['#3f7f28','#78c247','#4c9630','#93d65a'][r(4)]);
for(const t of [1,2])for(let i=0;i<12;i++){const x=t*16+r(14),y=4+r(11);d(x,y,2,1,'#5f4129');d(x,y-1,1,1,'#b08963')}
for(let i=0;i<11;i++){const x=193+r(14),h=5+r(9);d(x,16-h,1,h,i%2?'#5fae38':'#3f8a2a')}
d(216,7,1,9,'#3f8a2a');d(214,4,5,3,'#e8433a');d(215,3,3,5,'#e8433a');d(216,5,1,1,'#ffe14a')}
detail(atlas.getContext('2d'));
{const g=atlas.getContext('2d'),R2=n=>R()*n|0;noise(g,224,[222,205,145],.2);noise(g,240,[120,120,120],.2);noise(g,272,[240,245,250],.08);noise(g,288,[170,62,48],.2);
for(let y=0;y<16;y+=4){g.fillStyle='#4d4d4d';g.fillRect(240,y,16,1);g.fillStyle='#6e2a20';g.fillRect(288,y,16,1);for(let x=(y%8?2:6);x<16;x+=8){g.fillRect(288+x,y,1,4);g.fillStyle='#4d4d4d';g.fillRect(240+(x+y/4)%16,y,1,4);g.fillStyle='#6e2a20'}}
g.fillStyle='#dff6ff';g.fillRect(256,0,16,1);g.fillRect(256,15,16,1);g.fillRect(256,0,1,16);g.fillRect(271,0,1,16);for(let i=0;i<5;i++)g.fillRect(259+i,7-i,1,1)}
{const g=atlas.getContext('2d');['#e07a45','#ffd83d','#e81e1e','#2451d6','#4ff0ea','#22d45a'].forEach((c,i)=>{const x=(22+i)*16;noise(g,x,[128,128,128],.25);for(const [a,b] of [[2,3],[9,2],[6,8],[11,10],[3,11]]){g.fillStyle='#444';g.fillRect(x+a-1,b,5,3);g.fillStyle=c;g.fillRect(x+a,b,3,2);g.fillRect(x+a+1,b+2,2,1);g.fillStyle='#fff';g.fillRect(x+a,b,1,1)}});noise(g,448,[75,75,75],1);}
// вдвое более мелкие квадратные пиксели
const hi=cv(960,32,g=>{g.imageSmoothingEnabled=false;g.drawImage(atlas,0,0,960,32);g.globalCompositeOperation='source-atop';for(let x=0;x<960;x++)for(let y=0;y<32;y++){const k=R();if(k<.45){g.fillStyle=k<.22?'rgba(0,0,0,.13)':'rgba(255,255,255,.11)';g.fillRect(x,y,1,1)}}});
{const g=hi.getContext('2d');g.globalCompositeOperation='source-over';const d=(x,y,w,h,c)=>{g.fillStyle=c;g.fillRect(x,y,w,h)},wood=(x,c,line)=>{for(let j=0;j<32;j++)for(let i=0;i<32;i++)d(x+i,j,1,1,c[(j%8==7)?2:R()<.25?1:0]);for(let j=0;j<32;j+=8)d(x+(j*3)%29+1,j,1,7,line)};
// верстак: столешница с сеткой 3×3
wood(320,['#b88a50','#a97b43','#6e4c26'],'#6e4c26');d(322,2,28,28,'#4b301a');for(let a=0;a<3;a++)for(let b=0;b<3;b++){d(324+a*9,4+b*9,7,7,'#c99c62');d(324+a*9,4+b*9,7,1,'#e3bd85');d(324+a*9,10+b*9,7,1,'#8d6436')}
for(const x of [320,349])for(const y of [0,29]){d(x,y,3,3,'#555');d(x+1,y+1,1,1,'#ccc')}
// бок: пила и молоток на крючках
wood(352,['#a97b43','#96692f','#5f3f1e'],'#5f3f1e');d(352,0,32,4,'#6b4522');d(352,4,32,1,'#d5a96d');d(352,0,3,32,'#4b301a');d(381,0,3,32,'#4b301a');
d(357,8,4,7,'#3d2614');d(358,10,2,3,'#c99c62');d(356,15,6,13,'#c9ced2');d(356,15,1,13,'#fff');for(let y=16;y<28;y+=2)d(362,y,1,1,'#c9ced2');
d(370,8,9,5,'#8a9096');d(370,8,9,1,'#e8ecef');d(373,13,3,15,'#e0b47a');d(373,13,1,15,'#6b4522');for(const x of [358,374])d(x,6,1,2,'#222');
// сундук
for(const x of [640,672]){wood(x,['#9a6b2c','#8a5c22','#4a2f10'],'#4a2f10');d(x,0,32,2,'#2e1c08');d(x,30,32,2,'#2e1c08');d(x,0,2,32,'#2e1c08');d(x+30,0,2,32,'#2e1c08');for(const a of [6,23]){d(x+a,0,3,32,'#565b60');for(let y=3;y<32;y+=7)d(x+a+1,y,1,1,'#d8dde0')}}
d(672,11,32,2,'#2e1c08');d(685,8,6,10,'#2e1c08');d(686,9,4,8,'#cfd4d8');d(687,12,2,3,'#333');d(686,9,4,1,'#fff');d(928,0,32,32,'#b82e2e');d(928,0,32,10,'#f2f2f2');d(928,10,32,2,'#d9d9d9');d(928,28,32,4,'#7a4e26');d(928,0,2,32,'#7a4e26');d(958,0,2,32,'#7a4e26')}
// блоки: имя, тайлы (верх, бок, низ), прочность, инструмент, нужный уровень
const B=[null,['Трава',0,1,2,.9,'shovel',0],['Земля',2,2,2,.8,'shovel',0],['Камень',3,3,3,6,'pick',1],['Бревно',5,4,5,3,'axe',0],['Листва',6,6,6,.4,'',0],['Доски',7,7,7,2.5,'axe',0],['Уголь',8,8,8,7,'pick',1],['Железная руда',9,9,9,9,'pick',2],['Верстак',10,11,7,3,'axe',0],['Песок',14,14,14,.7,'shovel',0],['Булыжник',15,15,15,5,'pick',1],['Стекло',16,16,16,.5,'',0],['Снег',17,17,17,.5,'shovel',0],['Черепица',18,18,18,2,'pick',0],['Сундук',20,21,21,2.5,'axe',0],['Медная руда',22,22,22,7,'pick',2],['Золотая руда',23,23,23,8,'pick',3],['Редстоуновая руда',24,24,24,8,'pick',3],['Лазуритовая руда',25,25,25,8,'pick',2],['Алмазная руда',26,26,26,10,'pick',3],['Изумрудная руда',27,27,27,10,'pick',3],['Бедрок',28,28,28,1000000000.0,'pick',9],['Кровать',29,7,7,1.2,'axe',0]];
const W=144,H=72,D=24,world=new Uint8Array(W*W*H),I=(x,y,z)=>x+W*(z+W*y);
const get=(x,y,z)=>x<0||z<0||x>=W||z>=W||y<0?3:y>=H?0:world[I(x,y,z)];
const set=(x,y,z,v)=>{if(x>=0&&z>=0&&x<W&&z<W&&y>=0&&y<H)world[I(x,y,z)]=v};
const SEED=R()*1000,VIL=[[28,28],[68,68],[112,40]];
const rnd=(x,z)=>{const v=Math.sin(x*127.1+z*311.7+SEED)*43758.5;return v-Math.floor(v)};
function vn(x,z){const i=Math.floor(x),j=Math.floor(z),a=x-i,b=z-j,u=a*a*(3-2*a),v=b*b*(3-2*b),m=(p,q,t)=>p+(q-p)*t;return m(m(rnd(i,j),rnd(i+1,j),u),m(rnd(i,j+1),rnd(i+1,j+1),u),v)}
const far=(x,z)=>Math.min(...VIL.map(([a,b])=>Math.max(Math.abs(x-a),Math.abs(z-b))));
function height(x,z){let h=5+9*vn(x/29,z/22)+3*vn(x/9+5,z/9)+Math.max(0,vn(x/26+40,z/26)-.5)*40;const d=far(x,z);if(d<19)h=11+(h-11)*Math.max(0,d-13)/6;return D+Math.min(32,Math.floor(h))}
const ground=(x,z)=>height(x,z);
for(let x=0;x<W;x++)for(let z=0;z<W;z++){const h=height(x,z);for(let y=0;y<=h;y++){let v=y==h?(h>D+21?14:h<=D+10?10:h>D+18?3:1):y>h-3?(h<=D+10?10:2):3;if(!y)v=22;set(x,y,z,v)}}
for(const [id,n,my] of [[7,1600,D+22],[8,1100,D+14],[16,800,D+8],[17,350,D-6],[18,400,D-10],[19,300,D-4],[20,260,D-13],[21,150,D+16]])for(let i=0;i<n;i++){let x=R()*W|0,y=2+R()*(my-2)|0,z=R()*W|0;for(let k=0;k<7;k++){if(id!=18&&get(x,y,z)==3)set(x,y,z,id);const a=R()*3|0,d=R()<.5?1:-1;if(a==0)x+=d;else if(a==1)y+=d;else z+=d}}
for(let n=0;n<170;n++){let x=R()*W,z=R()*W,y=4+R()*(D+2),a=R()*6.3,b=R()*.8-.4;const big=n%14==0,len=big?8:45+R()*50;
for(let i=0;i<len;i++){const r=big?5+R()*2:1.6+R()*1.4;for(let X=Math.floor(x-r);X<=x+r;X++)for(let Z=Math.floor(z-r);Z<=z+r;Z++){const sur=height(X,Z);for(let Y=Math.floor(y-r*.7);Y<=y+r*.7;Y++)if(Y>1&&(Y<D+8||sur>D+12)&&!(far(X,Z)<15&&Y>D+5)&&(X-x)**2+(Z-z)**2+((Y-y)*1.4)**2<r*r)set(X,Y,Z,0)}
x+=Math.cos(a);z+=Math.sin(a);y+=b;a+=R()*.6-.3;b=Math.max(-.6,Math.min(n<45?.7:.3,b+R()*.3-.15))}}
for(let n=0;n<500;n++){const x=3+R()*(W-6)|0,z=3+R()*(W-6)|0,h=height(x,z),t=4+R()*3|0;if(get(x,h,z)!=1||get(x,h+1,z)||far(x,z)<15)continue;
for(let a=-2;a<=2;a++)for(let b=-2;b<=2;b++)for(let c=-1;c<=2;c++)if(Math.abs(a)+Math.abs(b)+Math.max(0,c)*1.5<4)set(x+a,h+t+c,z+b,5);
for(let y=1;y<=t;y++)set(x,h+y,z,4)}
const chests={};
function treasure(){const a=Array(27).fill(null);for(const [id,max,p] of [['bread',5,.7],['apple',4,.6],['meat',3,.5],['b6',20,.6],['stick',12,.5],['b7',9,.6],['ingot',6,.5],['gold',4,.3],['emerald',3,.3],['diamond',3,.25],['ipick',1,.2],['isword',1,.2],['ih',1,.15],['ic',1,.12],['il',1,.12],['ib',1,.15],['dsword',1,.05],['dc',1,.04]])if(R()<p){let i;do i=R()*27|0;while(a[i]);a[i]={id,n:1+R()*max|0}}return a}
function house(cx,cz,face){const y=D+11,loot=treasure();chests[[cx+2,y+1,cz-face*2]]=loot;for(let a=-4;a<=4;a++)for(let b=-4;b<=4;b++){const m=Math.max(Math.abs(a),Math.abs(b));
if(m<=3){set(cx+a,y,cz+b,11);if(m==3)for(let c=1;c<=3;c++)set(cx+a,y+c,cz+b,Math.abs(a)==3&&Math.abs(b)==3?4:c==2&&(Math.abs(a)<2||Math.abs(b)<2)?12:6)}
set(cx+a,y+8-m,cz+b,13)}
for(let c=1;c<=2;c++)set(cx,y+c,cz+face*3,0);set(cx-2,y+1,cz-face*2,9);set(cx+2,y+1,cz-face*2,15);set(cx,y+1,cz-face*2,23);set(cx+1,y+1,cz-face*2,23)}
for(const [cx,cz] of VIL){for(let k=-9;k<=9;k++){for(const o of [0,1]){set(cx+o,D+11,cz+k*.5|0,10);set(cx+k,D+11,cz+4+o,10);set(cx+k,D+11,cz-4-o,10)}}
for(const a of [-8,8])for(const b of [-8,8])house(cx+a,cz+b,-Math.sign(b));
for(let a=-1;a<=1;a++)for(let b=-1;b<=1;b++){if(a||b)set(cx+a,D+12,cz+b,11);set(cx+a,D+15,cz+b,13)}
for(const a of [-1,1])for(const b of [-1,1])for(const c of [D+13,D+14])set(cx+a,c,cz+b,4)}
const scene=new T.Scene(),cam=new T.PerspectiveCamera(75,innerWidth/innerHeight,.1,600),ren=new T.WebGLRenderer();
cam.rotation.order='YXZ';ren.setSize(innerWidth,innerHeight);document.body.prepend(ren.domElement);
onresize=()=>{cam.aspect=innerWidth/innerHeight;cam.updateProjectionMatrix();ren.setSize(innerWidth,innerHeight)};
scene.fog=new T.Fog(0xb3d9ff,45,120);const hemi=new T.HemisphereLight(0xddeeff,0x665544,.8),sun=new T.DirectionalLight(0xfff0d0,.6);scene.add(hemi,sun);
const mat=new T.MeshLambertMaterial({map:tex(hi),alphaTest:.5,vertexColors:true}),chunks={};
const F=[[[1,0,0],'10100 10010 11101 11011'],[[-1,0,0],'00000 00110 01001 01111'],[[0,1,0],'01100 11110 01001 11011'],[[0,-1,0],'00000 10010 00101 10111'],[[0,0,1],'00100 10110 01101 11111'],[[0,0,-1],'10000 00010 11001 01011']].map(([n,s])=>[n,s.split(' ').map(v=>[...v].map(Number))]);
function build(cx,cz){const p=[],n=[],u=[],ix=[],col=[];
for(let x=cx*16;x<cx*16+16;x++)for(let z=cz*16;z<cz*16+16;z++)for(let y=0,sur=height(x,z);y<H;y++){const v=get(x,y,z);if(!v)continue;
if(v==1&&!get(x,y+1,z)){const h=(x*73+z*151+x*z*7)%23;if(h<5){const t=h?12:13;for(const [a,b,c,e] of [[.15,.15,.85,.85],[.15,.85,.85,.15]]){const q=p.length/3;
for(const [px,pz,uu,vv] of [[a,b,0,0],[c,e,1,0],[a,b,0,1],[c,e,1,1]]){p.push(x+px,y+1+vv*.7,z+pz);n.push(0,1,0);col.push(1,1,1);u.push((t+.01+uu*.98)/30,vv)}
ix.push(q,q+1,q+2,q+2,q+1,q+3,q,q+2,q+1,q+2,q+3,q+1)}}}
for(const [d,cs] of F){const nb=get(x+d[0],y+d[1],z+d[2]);if(nb&&v!=15&&nb!=15&&v!=23&&nb!=23&&(nb!=12||v==12))continue;const t=B[v][d[1]>0?1:d[1]<0?3:2],s=p.length/3;
for(const c of cs){const k=v==15,bd=v==23;p.push(x+(k?.06+c[0]*.88:c[0]),y+(k?c[1]*.88:bd?c[1]*.55:c[1]),z+(k?.06+c[2]*.88:c[2]));n.push(...d);u.push((t+.01+c[3]*.98)/30,c[4]);
const a=d[0]?0:d[1]?1:2,[i,j]=[0,1,2].filter(k=>k!=a),q=[x+d[0],y+d[1],z+d[2]],o=(k,m)=>{const w=[...q];w[k]+=c[k]*2-1;if(m!=null)w[m]+=c[m]*2-1;return get(...w)?1:0},l=o(i),m=o(j),sh=.5+(l&&m?0:3-l-m-o(i,j))/6;const L=y+d[1]<sur-2?sh*.5:sh;const FS=d[1]>0?1:d[1]<0?.55:d[0]?.68:.84;col.push(L*FS,L*FS,L*FS)}ix.push(s,s+1,s+2,s+2,s+1,s+3)}}
const k=cx+','+cz;if(chunks[k]){scene.remove(chunks[k]);chunks[k].geometry.dispose()}
const g=new T.BufferGeometry();for(const [nm,a,s] of [['position',p,3],['normal',n,3],['uv',u,2],['color',col,3]])g.setAttribute(nm,new T.Float32BufferAttribute(a,s));
g.setIndex(ix);scene.add(chunks[k]=new T.Mesh(g,mat))}
for(const k in EDITS)world[k]=EDITS[k];
if(SAVE)for(const k in SAVE.chests){if(SAVE.chests[k])chests[k]=SAVE.chests[k];else delete chests[k]}
for(let a=0;a<W/16;a++)for(let b=0;b<W/16;b++)build(a,b);
let remote=false;const out={};
function edit(x,y,z,v){set(x,y,z,v);EDITS[I(x,y,z)]=v;if(!remote)out[I(x,y,z)]=v;const s=new Set();for(const [a,b] of [[0,0],[1,0],[-1,0],[0,1],[0,-1]]){const i=(x+a)>>4,j=(z+b)>>4;if(i>=0&&j>=0&&i<W/16&&j<W/16)s.add(i+' '+j)}s.forEach(k=>build(...k.split(' ').map(Number)))}
// небо: градиент, солнце, луна, звёзды
const sky=new T.Mesh(new T.SphereGeometry(400,32,16),new T.ShaderMaterial({side:T.BackSide,depthWrite:false,uniforms:{s:{value:new T.Vector3()}},
vertexShader:'varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
fragmentShader:`uniform vec3 s;varying vec3 d;void main(){vec3 v=normalize(d);float day=smoothstep(-.2,.3,s.y),h=max(v.y,0.);
vec3 c=mix(mix(vec3(.04,.05,.12),vec3(.7,.85,1.),day),mix(vec3(.0,.0,.04),vec3(.22,.48,.92),day),pow(h,.5));
c+=vec3(1.,.4,.1)*pow(max(dot(v,s),0.),6.)*(1.-smoothstep(0.,.45,abs(s.y)))*(1.-h);
float q=dot(v,s);c+=vec3(1.,.85,.5)*pow(max(q,0.),200.)*.5;c=mix(c,vec3(1.,.97,.8),smoothstep(.9988,.9991,q));
c=mix(c,vec3(.85,.87,.95),smoothstep(.9992,.9994,-q));
float st=fract(sin(dot(floor(v*180.),vec3(12.9,78.2,37.7)))*43758.5);c+=step(.997,st)*(1.-day)*h;gl_FragColor=vec4(c,1.);}`}));scene.add(sky);
const clouds=new T.Group(),cm=new T.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:.75});
function box(p,m,w,h,d,x,y,z){const o=new T.Mesh(new T.BoxGeometry(w,h,d),m);o.position.set(x,y,z);p.add(o);return o}
for(let i=0;i<22;i++){const x=R()*200-70,z=R()*200-70;for(let j=0;j<4;j++)box(clouds,cm,5+R()*7,1+R(),4+R()*5,x+R()*8,45+R(),z+R()*6)}scene.add(clouds);
const water=new T.Mesh(new T.PlaneGeometry(W,W),new T.MeshLambertMaterial({color:0x3a72d8,transparent:true,opacity:.65,side:T.DoubleSide}));water.rotation.x=-Math.PI/2;water.position.set(W/2,D+10.7,W/2);scene.add(water);
// животные из деталей с меховой текстурой
const fur=(c,spot)=>new T.MeshLambertMaterial({map:tex(cv(32,32,g=>{noise(g,0,c,.16,32,32);if(spot){g.fillStyle=spot;for(let i=0;i<7;i++){const x=R()*24|0,y=R()*24|0;g.fillRect(x,y,8,6);g.fillRect(x+2,y-2,4,10)}}
for(let i=0;i<90;i++){g.fillStyle=i%2?'rgba(0,0,0,.14)':'rgba(255,255,255,.18)';g.fillRect(R()*32|0,R()*30|0,1,2)}}))});
function merge(root){root.updateMatrixWorld(true);const back=new T.Matrix4().copy(root.matrixWorld).invert(),by=new Map(),list=[],walk=o=>{for(const c of [...o.children])if(c.isMesh){list.push(c);walk(c)}};walk(root);
for(const m of list){const q=m.geometry.toNonIndexed();q.applyMatrix4(new T.Matrix4().multiplyMatrices(back,m.matrixWorld));let a=by.get(m.material);if(!a)by.set(m.material,a=[[],[],[]]);['position','normal','uv'].forEach((k,i)=>{for(const v of q.attributes[k].array)a[i].push(v)});m.geometry.dispose();q.dispose()}
for(const m of list)m.parent.remove(m);
for(const [mt,a] of by){const q=new T.BufferGeometry();['position','normal','uv'].forEach((k,i)=>q.setAttribute(k,new T.Float32BufferAttribute(a[i],i==2?2:3)));root.add(new T.Mesh(q,mt))}}
const white=fur([240,240,235]),black=fur([30,25,22]),pink=fur([232,150,150]),horn=fur([220,200,150]),orange=fur([240,160,30]),red=fur([200,35,30]);
const animals=[];
const hair=fur([95,60,30]),skinM=fur([215,165,125]),cloth=[[60,100,160],[150,60,60],[80,130,70]].map(c=>fur(c)),hat=fur([200,170,80]);
const HP={cow:10,pig:10,sheep:8,hen:4,zombie:20,spider:16,man:20},MOB={cow:'Корова',pig:'Свинья',sheep:'Овца',hen:'Курица',zombie:'Зомби',spider:'Паук',man:'Житель'};
function animal(type,home){const g=new T.Group(),legs=[],bird=type=='hen';
if(type=='zombie'||type=='spider'){const spider=type=='spider',skin=fur(spider?[48,38,36]:[88,140,70]);
if(spider){box(g,skin,.55,.45,.5,0,.55,.2);box(g,skin,.85,.65,.9,0,.65,-.55);box(g,skin,.45,.4,.35,0,.55,.6);for(const e of [-1,1]){for(const [x,y] of [[.06,.62],[.17,.6],[.13,.7]])box(g,red,.07,.06,.03,e*x,y,.79);box(g,white,.05,.14,.05,e*.09,.35,.78);
for(let i=0;i<4;i++){const l=new T.Group();l.position.set(e*.25,.55,.45-i*.22);l.rotation.y=e*(i-1.5)*-.35;box(l,skin,.5,.09,.09,e*.25,.12,0).rotation.z=e*.5;box(l,black,.09,.6,.09,e*.55,-.08,0).rotation.z=e*.35;g.add(l);legs.push(l)}}}
else{const shirt=fur([50,130,140]),pants=fur([60,55,130]);box(g,shirt,.55,.7,.3,0,1.05,0);box(g,skin,.46,.46,.46,0,1.65,0);for(const e of [-1,1]){box(g,black,.11,.08,.02,e*.11,1.69,.235);box(g,shirt,.18,.2,.25,e*.37,1.3,.05);box(g,skin,.15,.15,.55,e*.37,1.3,.42);
const l=new T.Group();l.position.set(e*.14,.7,0);box(l,pants,.23,.62,.25,0,-.32,0);box(l,black,.24,.1,.3,0,-.66,.03);g.add(l);legs.push(l)}box(g,black,.2,.05,.02,0,1.52,.235);box(g,skin,.08,.1,.05,0,1.6,.25)}
legs.forEach(merge);merge(g);g.position.set(...home);scene.add(g);animals.push({g,legs,type,hostile:true,hp:HP[type],cd:1,dir:0,t:0,run:0});return}
if(type=='man'){const c=cloth[animals.length%3];box(g,c,.55,.7,.3,0,1.05,0);box(g,black,.57,.1,.32,0,.75,0);box(g,skinM,.45,.45,.45,0,1.65,0);box(g,hair,.48,.12,.48,0,1.9,-.01);box(g,hair,.48,.3,.08,0,1.73,-.22);
box(g,hat,.7,.06,.7,0,1.96,0);box(g,hat,.4,.18,.4,0,2.07,0);for(const s of [-1,1]){box(g,white,.1,.07,.02,s*.11,1.68,.23);box(g,black,.05,.06,.02,s*.1,1.68,.245);box(g,c,.17,.5,.2,s*.37,1.13,0);box(g,skinM,.15,.17,.17,s*.37,.8,0);
const l=new T.Group();l.position.set(s*.14,.7,0);box(l,hair,.22,.6,.24,0,-.32,0);box(l,black,.24,.1,.3,0,-.65,.03);g.add(l);legs.push(l)}
box(g,hair,.16,.04,.02,0,1.5,.235);box(g,skinM,.1,.15,.1,0,1.6,.27);box(g,white,.3,.08,.32,0,1.38,0);box(g,hat,.12,.1,.02,0,.75,.17);box(g,red,.42,.06,.42,0,2.02,0);
for(const y of [.93,1.07,1.21])box(g,hat,.05,.05,.02,0,y,.155);for(const s of [-1,1]){box(g,hair,.13,.035,.02,s*.11,1.75,.235);box(g,skinM,.06,.12,.12,s*.255,1.64,0);box(g,white,.19,.08,.22,s*.37,.91,0);box(g,skinM,.05,.09,.06,s*.29,.8,.06);box(g,c,.2,.12,.24,s*.33,1.36,0)}
legs.forEach(merge);merge(g);g.position.set(home[0]+R()*4-2,D+12,home[1]+2+R()*2);scene.add(g);animals.push({g,legs,type,home,hp:HP[type],dir:R()*6,t:0,run:0});return}
const skin=type=='cow'?fur([236,232,224],'#3a2a20'):type=='sheep'?fur([232,228,214]):type=='pig'?pink:white;
const face=type=='sheep'?fur([150,125,105]):skin;
box(g,skin,.7,.6,bird?.6:1.1,0,.75,0);
const hy=bird?1.2:1.1,hz=bird?.35:.72;box(g,face,.45,.45,.4,0,hy,hz);
for(const s of [-1,1]){box(g,white,.11,.11,.03,s*.13,hy+.07,hz+.21);box(g,black,.06,.07,.03,s*.12,hy+.06,hz+.23);
if(!bird){box(g,face,.2,.1,.08,s*.31,hy+.14,hz);box(g,pink,.1,.05,.02,s*.32,hy+.14,hz+.05)}
if(type=='cow')box(g,horn,.08,.22,.08,s*.17,hy+.31,hz-.05);
if(bird)box(g,skin,.08,.35,.45,s*.39,.78,-.02)}
if(bird){box(g,orange,.18,.1,.2,0,hy-.03,hz+.28);box(g,red,.06,.14,.22,0,hy+.29,hz);box(g,red,.08,.14,.05,0,hy-.17,hz+.2);box(g,white,.4,.35,.15,0,1,-.35)}
else{const nose=box(g,type=='sheep'?face:pink,.3,.2,.14,0,hy-.11,hz+.24);for(const s of [-1,1])box(nose,black,.05,.06,.02,s*.07,0,.075);
box(g,skin,.09,.45,.09,0,.75,-.6);box(g,black,.13,.15,.13,0,.5,-.6)}
if(type=='cow')box(g,pink,.35,.15,.35,0,.4,-.25);
if(type=='sheep')for(let i=0;i<10;i++)box(g,skin,.36,.3,.36,R()*.7-.35,.75+R()*.35,R()*1-.5);
for(const e of [-1,1]){box(g,black,.13,.03,.03,e*.12,hy+.135,hz+.215);box(g,white,.02,.025,.01,e*.135,hy+.075,hz+.248)}
if(bird){box(g,orange,.13,.05,.14,0,hy-.11,hz+.26);for(const e of [-1,1])for(let i=0;i<3;i++)box(g,skin,.05,.07,.3-i*.07,e*(.44+i*.01),.85-i*.1,-.06-i*.05);for(let i=-2;i<=2;i++)box(g,i%2?skin:white,.07,.34-Math.abs(i)*.05,.07,i*.08,1.12,-.41)}
else{box(g,black,.2,.025,.02,0,hy-.2,hz+.315);box(g,face,.34,.34,.24,0,.95,.55);box(g,skin,.6,.1,.96,0,1.08,-.02);box(g,skin,.5,.1,.92,0,.42,0);
if(type=='cow'){for(const e of [-1,1]){box(g,horn,.07,.07,.07,e*.23,hy+.42,hz-.05);for(const z of [-.34,-.16])box(g,pink,.06,.11,.06,e*.1,.29,z)}box(g,white,.16,.14,.02,0,hy+.13,hz+.205);box(g,horn,.14,.14,.05,0,.72,.58)}
if(type=='sheep')for(let i=0;i<5;i++)box(g,skin,.14,.13,.14,R()*.3-.15,hy+.25,hz-.08+R()*.14);
if(type=='pig'){for(const e of [-1,1]){box(g,pink,.14,.16,.05,e*.19,hy+.27,hz);box(g,white,.04,.07,.02,e*.09,hy-.21,hz+.32)}box(g,pink,.06,.06,.14,.07,.98,-.6);box(g,pink,.14,.06,.06,.11,1.04,-.66)}}
for(const x of [-.22,.22])for(const z of bird?[0]:[-.38,.38]){const l=new T.Group();l.position.set(x,.5,z);box(l,bird?orange:face,bird?.07:.18,.4,bird?.07:.18,0,-.2,0);box(l,bird?orange:black,.2,.1,bird?.26:.2,0,-.45,bird?.06:0);if(bird)for(const t of [-.09,0,.09])box(l,orange,.045,.05,.16,t,-.48,.16);else{box(l,face,.21,.18,.21,0,-.05,0);box(l,face,.15,.05,.15,0,-.39,0);box(l,white,.015,.1,.015,0,-.45,.105)}
g.add(l);legs.push(l)}
if(bird)g.scale.setScalar(.7);
legs.forEach(merge);merge(g);
const x=4+R()*(W-8),z=4+R()*(W-8);g.position.set(x,ground(x|0,z|0)+1,z);scene.add(g);animals.push({g,legs,type,hp:HP[type],dir:R()*6,t:0,run:0})}
for(let i=0;i<55;i++)animal(['cow','sheep','pig','hen'][i%4]);
for(const v of VIL)for(let i=0;i<3;i++)animal('man',v);
// предметы, значки, крафт
const NAME={stick:'Палка',meat:'Мясо',ingot:'Слиток железа'},ID={};B.forEach((b,i)=>{if(b){ID['b'+i]=i;NAME['b'+i]=b[0]}});
const TOOL={};for(const [m,mn,c,t] of [['w','деревянн.','#b48c54',1],['s','каменн.','#999',2],['i','железн.','#e8e8e8',3],['g','золот.','#ffd83d',1],['d','алмазн.','#4ff0ea',4]])
for(const [k,kn] of [['pick','Кирка'],['axe','Топор'],['shovel','Лопата'],['sword','Меч']]){TOOL[m+k]={k,t,c,sp:m=='g'?7:t};NAME[m+k]=kn+' ('+mn+')'}
const icons={};
const ARM={},FOOD={meat:6,bread:5,apple:4};
Object.assign(NAME,{gold:'Золотой слиток',copper:'Медный слиток',diamond:'Алмаз',emerald:'Изумруд',lapis:'Лазурит',redstone:'Редстоун',bread:'Хлеб',apple:'Яблоко'});
for(const [m,mn,c,v] of [['i','железн.','#d8d8d8',[2,6,5,2]],['d','алмазн.','#4ff0ea',[3,8,6,3]]])['h','c','l','b'].forEach((k,i)=>{ARM[m+k]={i,c,def:v[i]};NAME[m+k]=['Шлем','Нагрудник','Поножи','Ботинки'][i]+' ('+mn+')'});
const SHAPE=[[[8,7,16,7],[8,14,4,7],[20,14,4,7]],[[5,6,6,9],[21,6,6,9],[10,9,12,18]],[[9,6,14,6],[9,12,5,15],[18,12,5,15]],[[7,14,6,12],[19,14,6,12],[4,21,3,5],[25,21,3,5]]];
function icon(id){return icons[id]||(icons[id]=(cvs[id]=cv(32,32,g=>{const r=(c,x,y,w,h)=>{g.fillStyle=c;g.fillRect(x,y,w,h)},t=TOOL[id];
const paint=(c,l)=>{for(const [x,y,w,h] of l)r('#1c1410',x-1,y-1,w+2,h+2);for(const [x,y,w,h] of l)r(c,x,y,w,h);for(const [x,y,w] of l){r('rgba(255,255,255,.5)',x,y,w,1)}};
const line=(x,y,dx,dy,n,w)=>Array.from({length:n},(_,i)=>[x+dx*i,y+dy*i,w,w]);
const col={ingot:'#e8e8e8',gold:'#ffd83d',copper:'#e07a45',diamond:'#4ff0ea',emerald:'#22d45a',lapis:'#2451d6',redstone:'#e81e1e',meat:'#b8392c',bread:'#c98a35',apple:'#d8282a'}[id];
if(ID[id])g.drawImage(hi,B[ID[id]][2]*32,0,32,32,0,0,32,32);
else if(ARM[id])paint(ARM[id].c,SHAPE[ARM[id].i]);
else if(id=='arm'){for(let i=8;i<28;i++)r(i<20?'#d9a67e':'#3a8f8a',i,i-2,11,8)}
else if(id=='diamond'||id=='emerald')paint(col,[[11,6,10,4],[7,10,18,7],[10,17,12,5],[13,22,6,4]]);
else if(id=='ingot'||id=='gold'||id=='copper')paint(col,[[10,11,17,5],[5,16,19,7]]);
else if(col){paint(col,id=='bread'?[[6,12,20,11],[9,9,14,3]]:[[8,10,16,14],[11,7,10,3],[11,24,10,3]]);r('#6a3',15,3,3,5)}
else if(t)drawTool(g,id,t)
else paint('#8a6236',line(5,25,1,-1,20,3))})).toDataURL())}
const cvs={};
// u — вдоль рукояти (снизу слева вверх вправо), v — поперёк
function part(k,u,v){const a=Math.abs(v);
if(k=='sword'){if(Math.hypot(u+18,v)<2.7)return'gold';if(u>=-16&&u<-9&&a<1.8)return'grip';if(u>=-9&&u<-5.5&&a<8)return'gold';
if(u>=-5.5&&u<20&&a<(u<13?3.4:3.4*(20-u)/7))return a<.8&&u<13?'groove':'head'}
if(k=='pick'){const c=14-v*v*.05;if(u>c-6&&u<c+3&&a<2.6&&u>8)return'bind';if(a<15&&Math.abs(u-c)<3.5*(1-a/21))return'head';if(u>=-20&&u<13&&a<1.7)return u<-12?'grip':'wood'}
if(k=='axe'){if(v<-1.5&&v>-12.5+(u-9)*(u-9)*.05&&Math.abs(u-9)<2.5-v*.62)return v<-9.5+(u-9)*(u-9)*.05?'edge':'head';if(a<2.8&&u>5&&u<13)return'bind';if(v>0&&v<6&&u>6.5&&u<12)return'head';if(u>=-20&&u<17&&a<1.7)return u<-12?'grip':'wood'}
if(k=='shovel'){const w=u<13?6:6*Math.sqrt(Math.max(0,1-((u-13)/7)**2));if(u>=7&&u<20&&a<w)return a<.9&&u<14?'groove':'head';if(u>=4&&u<7&&a<2.8)return'bind';if(u>=-20&&u<-16.5&&a<5)return'grip';if(u>=-17&&u<4&&a<1.7)return'wood'}
return null}
function drawTool(g,id,t){const m=id[0],base={w:[184,138,78],s:[140,140,140],i:[216,220,226],g:[255,210,50],d:[60,230,220]}[m];
const at=(x,y)=>x<0||y<0||x>31||y>31?null:part(t.k,(x-y)/1.414,(x+y-31)/1.414);
const put=(x,y,c,k=1)=>{g.fillStyle=`rgb(${c.map(v=>Math.min(255,v*k)|0)})`;g.fillRect(x,y,1,1)};
for(let y=0;y<32;y++)for(let x=0;x<32;x++){const p=at(x,y);
if(!p){if(at(x-1,y)||at(x+1,y)||at(x,y-1)||at(x,y+1))put(x,y,[24,16,10]);continue}
let c=base,k=1;
if(p=='wood')c=[128,88,46];else if(p=='grip')c=(x-y+64)%4<2?[110,45,35]:[70,28,22];else if(p=='gold')c=m=='w'?[120,84,44]:[226,176,48];else if(p=='bind')c=(x+y)%3?[96,96,104]:[170,170,180];
if(p=='groove')k=.72;if(p=='edge')k=1.3;
if(p=='head'||p=='edge'){if(m=='w'&&(x+2*y)%7==0)k*=.75;if(m=='s'){const n=(x*7+y*13)%11;if(n<2)k*=.7;else if(n==5)k*=1.2}if((m=='d'||m=='g'||m=='i')&&(x*5+y*3)%23==0)k*=1.55}
if(!at(x,y-1)||!at(x-1,y))k*=1.3;else if(!at(x,y+1)||!at(x+1,y))k*=.65;
put(x,y,c,k)}}
const RC=[['b6',4,['L'],{L:'b4'}],['stick',4,['P','P'],{P:'b6'}],['b9',1,['PP','PP'],{P:'b6'}],['ingot',1,['O','C'],{O:'b8',C:'b7'}]];
RC.push(['b15',1,['PPP','P P','PPP'],{P:'b6'}],['b23',1,['PPP','WWW'],{P:'b5',W:'b6'}]);
RC.push(['gold',1,['O','C'],{O:'b17',C:'b7'}],['copper',1,['O','C'],{O:'b16',C:'b7'}]);
for(const [m,x] of [['i','ingot'],['d','diamond']])['MMM|M M','M M|MMM|MMM','MMM|M M|M M','M M|M M'].forEach((p,i)=>RC.push([m+'hclb'[i],1,p.split('|'),{M:x}]));
for(const [m,x] of [['w','b6'],['s','b3'],['i','ingot'],['g','gold'],['d','diamond']])for(const [k,p] of [['pick',['MMM',' S ',' S ']],['axe',['MM','MS',' S']],['shovel',['M','S','S']],['sword',['M','M','S']]])RC.push([m+k,1,p,{M:x,S:'stick'}]);
const inv=Array(36).fill(null),grid=Array(9).fill(null);let sel=0,cursor=null,size=2,open=false,chest=null;
const armor=[null,null,null,null],defense=()=>armor.reduce((a,q)=>a+(q?ARM[q.id].def:0),0),MAX=id=>TOOL[id]||ARM[id]?1:64,cur=()=>inv[sel]&&inv[sel].id,count=id=>inv.reduce((a,s)=>a+(s&&s.id==id?s.n:0),0);
function add(id,n=1,from=0,to=36,inv_=null){const a=inv_||inv;for(let i=from;i<to&&n;i++){const s=a[i];if(s&&s.id==id){const m=Math.min(n,MAX(id)-s.n);s.n+=m;n-=m}}
for(let i=from;i<to&&n;i++)if(!a[i]){const m=Math.min(n,MAX(id));a[i]={id,n:m};n-=m}ui();return n}
function dec(a,i){if(--a[i].n<1)a[i]=null}
function click(a,i,e){const s=a[i];
if(e.shiftKey&&s&&a===inv&&!chest&&ARM[s.id]&&!armor[ARM[s.id].i]){armor[ARM[s.id].i]=s;a[i]=null}else if(e.shiftKey){if(s){a[i]=null;const r=a===grid||a===chest?add(s.id,s.n):chest?add(s.id,s.n,0,27,chest):i<9?add(s.id,s.n,9,36):add(s.id,s.n,0,9);if(r)a[i]={id:s.id,n:r}}}
else if(e.button==2){if(cursor){if(!s)a[i]={id:cursor.id,n:0};if(a[i].id==cursor.id&&a[i].n<MAX(cursor.id)){a[i].n++;if(!--cursor.n)cursor=null}}else if(s){const h=Math.ceil(s.n/2);cursor={id:s.id,n:h};s.n-=h;if(!s.n)a[i]=null}}
else if(cursor&&s&&s.id==cursor.id){const m=Math.min(cursor.n,MAX(s.id)-s.n);s.n+=m;cursor.n-=m;if(!cursor.n)cursor=null}
else{a[i]=cursor;cursor=s}ui()}
function match(){const c=grid.map((v,i)=>v&&[i%3,i/3|0,v.id]).filter(v=>v);if(!c.length)return;const x=Math.min(...c.map(v=>v[0])),y=Math.min(...c.map(v=>v[1]));
return RC.find(([,,p,m])=>{let n=0;for(let r=0;r<p.length;r++)for(let k=0;k<p[r].length;k++)if(p[r][k]!=' '){n++;const g=x+k<3&&y+r<3&&grid[(y+r)*3+x+k];if(!g||g.id!=m[p[r][k]])return false}return n==c.length})}
function output(e){const m=match();if(!m)return;const [id,n]=m,use=()=>grid.forEach((v,i)=>v&&dec(grid,i));
if(e.shiftKey){while(match()==m&&inv.some(s=>!s||s.id==id&&s.n+n<=MAX(id))){add(id,n);use()}}
else if(!cursor||cursor.id==id&&cursor.n+n<=MAX(id)){cursor={id,n:n+(cursor?cursor.n:0)};use()}ui()}
const clear=()=>grid.forEach((v,i)=>{if(v){grid[i]=null;add(v.id,v.n)}});
const needs=([,,p,m])=>{const o={};for(const c of p.join(''))if(c!=' ')o[m[c]]=(o[m[c]]||0)+1;return o};
function fill(rc,all){const [,,p,m]=rc;clear();if(p.length>size||p[0].length>size)return say('Нужен верстак: поставь его и нажми по нему правой кнопкой');
const need=needs(rc),t=Math.min(all?64:1,...Object.keys(need).map(k=>count(k)/need[k]|0));if(!t)return say('Не хватает материалов');
p.forEach((row,r)=>[...row].forEach((c,k)=>{if(c==' ')return;const id=m[c];grid[r*3+k]={id,n:t};let left=t;for(let i=35;i>=0&&left;i--)while(left&&inv[i]&&inv[i].id==id){dec(inv,i);left--}}));ui()}
const DMG={sword:{w:4,g:4,s:5,i:6,d:7},axe:{w:7,g:7,s:9,i:9,d:9},pick:{w:2,g:2,s:3,i:4,d:5},shovel:{w:2,g:2,s:3,i:4,d:5}},damage=id=>TOOL[id]?DMG[TOOL[id].k][id[0]]:1;
const info=id=>NAME[id]+(TOOL[id]?'\nУрон: '+damage(id)+(TOOL[id].k=='sword'?'':'\nСкорость добычи: '+TOOL[id].sp):ARM[id]?'\nЗащита: '+ARM[id].def:FOOD[id]?'\nСытость: +'+FOOD[id]:'');
function slot(el,it,f,tip){el.innerHTML=it?`<img src="${icon(it.id)}" draggable="false"><b>${it.n>1?it.n:''}</b>`:'';const text=it?(tip||info(it.id)):tip||'';el.onmouseenter=el.onmousemove=e=>{if(!text)return;const t=$('tip');showTip(t,text,it&&it.id);t.style.display='block';t.style.left=e.clientX+14+'px';t.style.top=e.clientY+10+'px'};el.onmouseleave=()=>$('tip').style.display='none';el.onmousedown=e=>{e.preventDefault();f(e)};return el}
const RARE={w:'#e0b47a',s:'#cfcfcf',i:'#ffffff',g:'#ffd83d',d:'#4ff0ea'};
const color=id=>TOOL[id]?RARE[id[0]]:ARM[id]?RARE[id[0]]:id=='diamond'?RARE.d:id=='gold'?RARE.g:'#ffffff';
function showTip(box,text,id){box.textContent='';text.split('\n').forEach((line,i)=>{const d=document.createElement('div');d.textContent=line;d.className=!i?'tn':line.startsWith('Урон')?'td':'ti';if(!i)d.style.color=color(id);box.append(d)})}
const mk=()=>{const d=document.createElement('div');d.className='s';return d};
function row(box,from,to,a=inv){$(box).innerHTML='';for(let i=from;i<to;i++){const d=slot(mk(),a[i],e=>click(a,i,e));if(box=='hot'&&i==sel)d.className='s sel';$(box).append(d)}}
function ui(){row('hot',0,9);const h=cur();setHand(h||'arm');
if(h)showTip($('iname'),info(h).split('\n').slice(0,2).join('\n'),h);else $('iname').textContent='';if(!open)$('tip').style.display='none';$('cur').style.display=cursor?'':'none';if(cursor)$('cur').src=icon(cursor.id);if(!open)return;
$('armor').innerHTML='Броня: ';$('armor').style.display=chest?'none':'flex';armor.forEach((q,i)=>$('armor').append(slot(mk(),q,e=>{if(cursor){if(!ARM[cursor.id]||ARM[cursor.id].i!=i)return;[armor[i],cursor]=[cursor,q]}else if(q){armor[i]=null;if(e.shiftKey){if(add(q.id,1))armor[i]=q}else cursor=q}ui()},q?NAME[q.id]:['Шлем','Нагрудник','Поножи','Ботинки'][i])));row('inv',9,36);row('bot',0,9);$('left').style.display=chest?'none':'';$('craft').style.display=chest?'none':'flex';$('chest').style.display=chest?'grid':'none';
if(chest){row('chest',0,27,chest);$('title').textContent='Сундук';return}$('title').textContent=size==3?'Верстак 3×3':'Крафт 2×2';const G=$('grid');G.innerHTML='';G.style.display='grid';G.style.gridTemplateColumns=`repeat(${size},50px)`;
for(let r=0;r<size;r++)for(let k=0;k<size;k++)G.append(slot(mk(),grid[r*3+k],e=>click(grid,r*3+k,e)));
const m=match();slot($('out'),m&&{id:m[0],n:m[1]},output);$('book').innerHTML='';
for(const rc of RC){const need=needs(rc),ks=Object.keys(need),d=slot(mk(),{id:rc[0],n:rc[1]},e=>fill(rc,e.shiftKey),info(rc[0])+'\nНужно: '+ks.map(k=>NAME[k]+' ×'+need[k]).join(', '));
d.style.opacity=ks.every(k=>count(k)>=need[k])?1:.4;$('book').append(d)}}
let msgT=0;function say(t){$('msg').textContent=t;msgT=6}
function toggle(s,c){open=!open;size=s;chest=open&&c||null;if(!open){clear();if(cursor){add(cursor.id,cursor.n);cursor=null}}$('win').style.display=open?'flex':'none';mining=false;
if(open){if(!isMobile)document.exitPointerLock()}else{if(!isMobile)ren.domElement.requestPointerLock()}if($('mctrl'))$('mctrl').style.display=!open&&!paused&&isMobile?'block':'none';ui()}
const pix=(rows,c)=>cv(9,9,g=>rows.split(' ').forEach((r,y)=>[...r].forEach((ch,x)=>{if(ch!='.'){g.fillStyle=ch=='#'?'#111':ch=='w'?'#fff':c;g.fillRect(x,y,1,1)}}))).toDataURL();
const PIX=[pix('.##...##. #oo#.#oo# #owooooo# #ooooooo# #ooooooo# .#ooooo#. ..#ooo#.. ...#o#... ....#....','#e3201b'),pix('....###.. ...#ooo#. ..#owooo# ..#ooooo# ..#ooooo# .#w#ooo#. #ww####.. #w#...... .#.......','#b06a2c'),pix('......... .##...##. #oo###oo# #ooooooo# .#ooooo#. .#ooooo#. .#ooooo#. ..#####.. .........','#cfd4da')];
let hud='',saveT=5,spawnT=5,night=1,eating=0,lastHp=20,flash=0;
const redMats=new Map(),hurtMat=m=>{if(!redMats.has(m)){const c=m.clone();c.emissive.setHex(0x991515);redMats.set(m,c)}return redMats.get(m)};
const tint=(a,on)=>a.g.traverse(o=>{if(!o.isMesh)return;o.userData.m=o.userData.m||o.material;o.material=on?hurtMat(o.userData.m):o.userData.m});
const bits=[],bitG=new T.BoxGeometry(.11,.11,.11),bitM={},COL=[0,0x6b9b35,0x86603e,0x808080,0x684c2c,0x307026,0xb48c54,0x333333,0xd8a070,0xa97b43,0xdecd91,0x777777,0xcceeff,0xf0f5fa,0xaa3e30,0x8a5c22,0xe07a45,0xffd83d,0xe81e1e,0x2451d6,0x4ff0ea,0x22d45a,0x4b4b4b];
function burst(x,y,z,c,n=8){const m=bitM[c]||(bitM[c]=new T.MeshLambertMaterial({color:c}));for(let i=0;i<n;i++){const o=new T.Mesh(bitG,m);o.position.set(x+R()*.6-.3,y+R()*.6-.3,z+R()*.6-.3);scene.add(o);bits.push({o,t:.6,v:[R()*3-1.5,R()*3+1,R()*3-1.5]})}}
const cracks=[1,2,3,4].map(n=>tex(cv(16,16,g=>{g.fillStyle='rgba(0,0,0,.75)';for(let k=0;k<n*2;k++){let x=8,y=8;for(let i=0;i<7;i++){g.fillRect(x,y,1,1);x+=Math.round(Math.sin(k*2.4)+R()-.5);y+=Math.round(Math.cos(k*2.4)+R()-.5)}}})));
const crack=new T.Mesh(new T.BoxGeometry(1.006,1.006,1.006),new T.MeshBasicMaterial({map:cracks[0],transparent:true,depthWrite:false}));scene.add(crack);
const flat={},mat1=c=>flat[c]||(flat[c]=new T.MeshLambertMaterial({color:c}));
function model(id){const g=new T.Group();
if(id=='arm'){box(g,mat1('#d9a67e'),.22,.22,.55,0,0,-.15);box(g,mat1('#3a8f8a'),.24,.24,.3,0,0,.25)}
else if(ID[id]){const b=B[ID[id]],face=t=>new T.MeshLambertMaterial({map:tex(cv(32,32,c=>c.drawImage(hi,t*32,0,32,32,0,0,32,32)))}),side=face(b[2]);box(g,[side,side,face(b[1]),face(b[3]),side,side],.5,.5,.5,0,0,0)}
else{icon(id);const d=cvs[id].getContext('2d').getImageData(0,0,32,32).data;for(let y=0;y<32;y++)for(let x=0;x<32;x++){const i=(y*32+x)*4;if(d[i+3]>100)box(g,mat1(`rgb(${d[i]&248},${d[i+1]&248},${d[i+2]&248})`),.025,.025,.06,(x-15.5)*.025,(15.5-y)*.025,0)}merge(g)}
return g}
ren.autoClear=false;const hs=new T.Scene(),hc=new T.PerspectiveCamera(60,innerWidth/innerHeight,.05,10),arm=new T.Group();
hs.add(new T.HemisphereLight(0xffffff,0x776655,1),arm);addEventListener('resize',()=>{hc.aspect=innerWidth/innerHeight;hc.updateProjectionMatrix()});
let heldId='';function setHand(id){if(id==heldId)return;heldId=id;arm.clear();const m=model(id);
if(ID[id]){m.scale.setScalar(.55);m.rotation.y=.7}else if(id!='arm'){m.scale.setScalar(.65);m.rotation.set(0,-.35,0)}else m.rotation.set(.45,.25,0);arm.add(m)}
const drops=[];function throwItem(id,n){const o=model(id);o.scale.setScalar(.45);o.position.set(P.x,P.y+1.3,P.z);scene.add(o);drops.push({o,id,n,age:0,vx:-Math.sin(yaw)*4,vy:2+pitch*4,vz:-Math.cos(yaw)*4})}
function stepDrops(dt){for(let i=drops.length-1;i>=0;i--){const q=drops[i],p=q.o.position;q.age+=dt;q.o.rotation.y+=dt*2;q.vy-=14*dt;
const nx=p.x+q.vx*dt,nz=p.z+q.vz*dt;if(!get(Math.floor(nx),Math.floor(p.y),Math.floor(nz))){p.x=nx;p.z=nz}const ny=p.y+q.vy*dt;if(get(Math.floor(p.x),Math.floor(ny-.2),Math.floor(p.z))){q.vy=0;q.vx*=.8;q.vz*=.8}else p.y=ny;
if(q.age>1.2&&Math.hypot(p.x-P.x,p.y-P.y-.6,p.z-P.z)<1.4){const left=add(q.id,q.n);if(left)q.n=left;else{scene.remove(q.o);drops.splice(i,1)}}}}
const SIZE={cow:[.45,1.3,.95],sheep:[.45,1.3,.95],pig:[.4,1.1,.95],hen:[.2,.9,.35],zombie:[.3,1.85,.35],man:[.3,1.85,.3],spider:[.5,.9,.8]};
const HEART=['.##.##.','#######','#######','.#####.','..###..','...#...'];
function label(a){const hp=Math.max(0,a.hp);if(a.shown===hp)return;a.shown=hp;
const c=cv(256,56,g=>{const n=HP[a.type]/2,x0=128-n*12;g.font='bold 20px Verdana';g.textAlign='center';g.lineWidth=4;g.strokeStyle='#000';const t=MOB[a.type]+'  '+hp+'/'+HP[a.type];g.strokeText(t,128,22);g.fillStyle='#fff';g.fillText(t,128,22);
for(let i=0;i<n;i++)HEART.forEach((row,y)=>[...row].forEach((ch,x)=>{if(ch!='#')return;g.fillStyle=hp>=i*2+2||(hp>i*2&&x<4)?'#ff2a2a':'#3a1212';g.fillRect(x0+i*24+x*3+1,32+y*3,3,3)}))});
if(!a.tag){a.tag=new T.Sprite(new T.SpriteMaterial({transparent:true}));const k=a.type=='hen'?.7:1;a.tag.scale.set(1.7/k,.37/k,1);a.tag.position.y=(SIZE[a.type][1]+.55)/k;a.g.add(a.tag)}
else a.tag.material.map.dispose();
a.tag.material.map=new T.CanvasTexture(c);a.tag.material.needsUpdate=true}
function fits(x,y,z,r,h){for(const a of [-r,0,r])for(const b of [-r,0,r])for(const c of [.02,Math.min(1,h),h])if(get(Math.floor(x+a),Math.floor(y+c),Math.floor(z+b)))return false;return true}
// управление и физика
const SY=height(28,43)+2,P={x:28.5,y:SY,z:43.5,vy:0,on:false,hp:20,food:20,fall:0};
let yaw=0,pitch=0,mining=false,prog=0,target='',swing=0,clock=60,tick=0;const keys={};
let paused=true,fov=75,sens=1,run=false,lastW=0;
let pct=100;const setF=d=>{fov=Math.max(60,Math.min(110,fov+d));$('fv').textContent=fov;cam.fov=fov;cam.updateProjectionMatrix()},setS=d=>{pct=Math.max(20,Math.min(300,pct+d));sens=pct/100;$('sv').textContent=pct};
$('f0').onclick=()=>setF(-5);$('f1').onclick=()=>setF(5);$('s0').onclick=()=>setS(-10);$('s1').onclick=()=>setS(10);
const menu=v=>{paused=v;mining=false;$('menu').style.display=v?'flex':'none';if($('mctrl'))$('mctrl').style.display=!v&&!open&&isMobile?'block':'none'};
let isMobile=(/Android|iPhone|iPad|iPod|Mobile/i.test(navigator.userAgent)||'ontouchstart' in window&&innerWidth<900);
const setDev=m=>{isMobile=m;$('devPC').className='dev-btn'+(m?'':' active');$('devMob').className='dev-btn'+(m?' active':'');$('mctrl').style.display=m&&!paused&&!open?'block':'none'};
$('devPC').onclick=()=>setDev(false);$('devMob').onclick=()=>setDev(true);setDev(isMobile);
function toggleFS(){const d=document.documentElement;if(!document.fullscreenElement){if(d.requestFullscreen)d.requestFullscreen().catch(()=>{});else if(d.webkitRequestFullscreen)d.webkitRequestFullscreen()}else{if(document.exitFullscreen)document.exitFullscreen()}}
$('fsBtn').onclick=e=>{e.stopPropagation();toggleFS()};
document.addEventListener('fullscreenchange',()=>{$('fsBtn').textContent=document.fullscreenElement?'✕ Выйти из экр.':'⛶ Весь экран'});
const act=(btn,k)=>{if(!btn)return;const dn=e=>{e.preventDefault();keys[k]=1},up=e=>{e.preventDefault();keys[k]=0};btn.addEventListener('touchstart',dn,{passive:false});btn.addEventListener('touchend',up,{passive:false});btn.addEventListener('touchcancel',up,{passive:false});btn.addEventListener('mousedown',dn);btn.addEventListener('mouseup',up);btn.addEventListener('mouseleave',up)};
act($('mW'),'KeyW');act($('mS'),'KeyS');act($('mA'),'KeyA');act($('mD'),'KeyD');act($('mJmp'),'Space');act($('mSnk'),'ShiftLeft');
const bindTap=(id,fn)=>{const b=$(id);if(!b)return;b.addEventListener('touchstart',e=>{e.preventDefault();fn(1)},{passive:false});b.addEventListener('touchend',e=>{e.preventDefault();fn(0)},{passive:false});b.addEventListener('mousedown',e=>{e.preventDefault();fn(1)});b.addEventListener('mouseup',e=>{e.preventDefault();fn(0)})};
bindTap('mBrk',d=>{if(d)el.onmousedown({button:0});else{mining=false}});
bindTap('mPut',d=>{if(d)el.onmousedown({button:2});else{eating=0}});
if($('mInv'))$('mInv').addEventListener('touchstart',e=>{e.preventDefault();toggle(2)},{passive:false});
if($('mInv'))$('mInv').addEventListener('mousedown',e=>{e.preventDefault();toggle(2)});
const el=ren.domElement;el.oncontextmenu=e=>e.preventDefault();
let touchLookId=null,lastTX=0,lastTY=0;
el.addEventListener('touchstart',e=>{if(!isMobile||open||paused)return;for(const t of e.changedTouches){if(touchLookId===null){touchLookId=t.identifier;lastTX=t.clientX;lastTY=t.clientY}}},{passive:true});
el.addEventListener('touchmove',e=>{if(!isMobile||open||paused||touchLookId===null)return;for(const t of e.changedTouches){if(t.identifier===touchLookId){yaw-=(t.clientX-lastTX)*.005*sens;pitch=Math.max(-1.55,Math.min(1.55,pitch-(t.clientY-lastTY)*.005*sens));lastTX=t.clientX;lastTY=t.clientY}}},{passive:true});
el.addEventListener('touchend',e=>{for(const t of e.changedTouches){if(t.identifier===touchLookId)touchLookId=null}},{passive:true});
$('play').onclick=()=>{joined=true;$('nick').blur();$('play').textContent='Продолжить';menu(false);$('mctrl').style.display=isMobile&&!open?'block':'none';if(!isMobile)ren.domElement.requestPointerLock();else if(!document.fullscreenElement&&document.documentElement.requestFullscreen)document.documentElement.requestFullscreen().catch(()=>{})};
document.onpointerlockchange=()=>{if(!open&&!isMobile)menu(!document.pointerLockElement)};
document.oncontextmenu=e=>e.preventDefault();onwheel=e=>{if(!open&&!paused){sel=(sel+(e.deltaY>0?1:8))%9;ui()}};
onkeydown=e=>{if(e.target.id=='nick'){if(e.code=='Enter')$('play').onclick();return}if(e.code=='KeyW'&&!e.repeat){const t=performance.now();run=t-lastW<300;lastW=t}keys[e.code]=1;if(paused)return;if(e.code=='KeyE'||(e.code=='Escape'&&open))toggle(2);
if(e.code=='KeyQ'&&!open&&inv[sel]){const q=inv[sel],c=e.shiftKey?q.n:1;throwItem(q.id,c);q.n-=c;if(!q.n)inv[sel]=null;swing=1;ui()}const n=+e.key;if(n>0){sel=n-1;ui()}};
onkeyup=e=>keys[e.code]=0;onblur=()=>{for(const k in keys)keys[k]=0;mining=false};

onmousemove=e=>{$('cur').style.left=e.clientX-18+'px';$('cur').style.top=e.clientY-18+'px';if(open||paused||!(document.pointerLockElement||e.buttons))return;yaw-=e.movementX*.0025*sens;pitch=Math.max(-1.55,Math.min(1.55,pitch-e.movementY*.0025*sens))};
onmouseup=()=>{mining=false;eating=0};
function ray(){const d=new T.Vector3();cam.getWorldDirection(d);let prev;for(let t=0;t<5;t+=.02){const c=[cam.position.x+d.x*t,cam.position.y+d.y*t,cam.position.z+d.z*t].map(Math.floor);if(get(...c))return{c,prev,t,d};prev=c}return{t:5,d}}
function hits(x,y,z){for(let a=-.3;a<=.3;a+=.6)for(let b=-.3;b<=.3;b+=.6)for(const h of [0,.9,1.7])if(get(Math.floor(x+a),Math.floor(y+h),Math.floor(z+b)))return true;return false}
el.onmousedown=e=>{if(open){if(cursor){throwItem(cursor.id,cursor.n);cursor=null;ui()}return}if(!isMobile&&!document.pointerLockElement){el.requestPointerLock();return}const r=ray(),h=cur();swing=1;
if(e.button==2){if(r.c){if(get(...r.c)==9)return toggle(3);if(get(...r.c)==15)return toggle(2,chests[r.c.join()]||(chests[r.c.join()]=Array(27).fill(null)));if(get(...r.c)==23){if(night<.45){clock=60;P.hp=20;P.food=Math.max(P.food,16);say('Доброе утро! Ночь пропущена.');sync(true)}else say('Спать можно только ночью');return}}if(ARM[h]){const k=ARM[h].i,o=armor[k];armor[k]=inv[sel];inv[sel]=o;ui();return}if(FOOD[h]){if(P.food<20)eating=.01;else say('Ты не голоден');return}if(!r.c)return;if(ID[h]&&r.prev){const [x,y,z]=r.prev;set(x,y,z,ID[h]);const bad=hits(P.x,P.y,P.z);set(x,y,z,0);if(!bad&&x>=0&&z>=0&&x<W&&z<W&&y<H){if(ID[h]==23){const dx=Math.abs(Math.sin(yaw))>Math.abs(Math.cos(yaw))?Math.sign(-Math.sin(yaw)):0,dz=dx?0:Math.sign(-Math.cos(yaw)),x2=x+dx,z2=z+dz;if(x2>=0&&z2>=0&&x2<W&&z2<W&&!get(x2,y,z2)){edit(x,y,z,23);edit(x2,y,z2,23);dec(inv,sel);ui()}else say('Нет места для кровати 2×1')}else{edit(x,y,z,ID[h]);dec(inv,sel);ui()}}}return}
for(const a of animals){if(a.dead)continue;const v=a.g.position.clone();v.y+=.7;v.sub(cam.position);const t=v.dot(r.d);
if(t>0&&t<Math.min(4,r.t)&&v.addScaledVector(r.d,-t).length()<.7){const w=TOOL[h];a.hp-=damage(h);a.run=4;a.dir=yaw+Math.PI;a.hurt=.4;tint(a,true);const p=a.g.position,kx=p.x+Math.sin(a.dir)*.6,kz=p.z+Math.cos(a.dir)*.6;if(fits(kx,p.y,kz,...SIZE[a.type].slice(0,2))){p.x=kx;p.z=kz}a.vy=4;burst(p.x,p.y+.8,p.z,0xcc2222,5);
if(a.hp<=0){a.dead=.6;if(a.type=='man'){}else if(!a.hostile){add('meat',a.type=='hen'?1:2);setTimeout(()=>animal(a.type),30000)}else if(R()<.4)add(a.type=='zombie'?'ingot':'apple')}return}}
for(const id in others){const g=others[id];const v=g.position.clone();v.y+=1.0;v.sub(cam.position);const t=v.dot(r.d);
if(t>0&&t<Math.min(4.2,r.t)&&v.addScaledVector(r.d,-t).length()<.8){const dmg=damage(h);hitsOut.push({target:id,dmg,dir:yaw});burst(g.position.x,g.position.y+1.0,g.position.z,0xcc2222,6);say('Удар по игроку ('+dmg+' урона)');return}}
mining=true};
const mark=new T.LineSegments(new T.EdgesGeometry(new T.BoxGeometry(1.01,1.01,1.01)),new T.LineBasicMaterial({color:0}));scene.add(mark);
function step(dt){
const active=!paused&&!open,f=active?(keys.KeyW?1:0)-(keys.KeyS?1:0):0,s=active?(keys.KeyD?1:0)-(keys.KeyA?1:0):0,low=active&&(keys.ShiftLeft||keys.ShiftRight),fast=active&&run&&f>0&&!low,sp=(low?1.5:fast?6.5:4.5)*dt/(Math.hypot(f,s)||1);
const dx=(-Math.sin(yaw)*f+Math.cos(yaw)*s)*sp,dz=(-Math.cos(yaw)*f-Math.sin(yaw)*s)*sp;
const ok=(x,z)=>!hits(x,P.y,z)&&(!low||!P.on||hits(x,P.y-.1,z));if(ok(P.x+dx,P.z))P.x+=dx;if(ok(P.x,P.z+dz))P.z+=dz;
cam.fov+=(fov+(fast?10:0)-cam.fov)*Math.min(1,dt*8);cam.updateProjectionMatrix();
if(active&&keys.Space&&P.on)P.vy=8;P.vy-=22*dt;if(P.y<D+10.2&&P.y>D+4&&height(Math.floor(P.x),Math.floor(P.z))<D+10){P.vy=active&&keys.Space?3.5:Math.max(P.vy,-2);P.fall=0}const ny=P.y+P.vy*dt;
if(hits(P.x,ny,P.z)){if(P.vy<0){if(P.fall>3.5)P.hp-=Math.floor(P.fall-3);P.fall=0;P.on=true}P.vy=0}else{if(ny<P.y)P.fall+=P.y-ny;P.y=ny;P.on=false}
cam.position.set(P.x,P.y+(low?1.3:1.55),P.z);cam.rotation.set(pitch,yaw,0);
const r=ray();mark.visible=!!r.c;if(r.c)mark.position.set(...r.c).addScalar(.5);
let part=0;if(mining&&r.c){const k=r.c.join();if(k!=target){target=k;prog=0}
const v=get(...r.c),b=B[v],t=TOOL[cur()],good=t&&t.k==b[5],time=b[4]/(good?1+t.sp*1.7:1);prog+=dt;part=prog/time;swing=swing||1;
if(part>=1){if(v==15&&chests[k]){chests[k].forEach((q,i)=>{if(q){const left=add(q.id,q.n);chests[k][i]=left?{id:q.id,n:left}:null}});if(chests[k].some(q=>q))say('Освободи инвентарь');else{delete chests[k];add('b15');edit(...r.c,0)}}
else{if(b[6]&&!(t&&t.k=='pick'&&t.t>=b[6]))say(v==22?'Бедрок не сломать':b[6]>2?'Нужна железная или алмазная кирка':b[6]>1?'Нужна каменная кирка или лучше':'Без кирки камень не добыть');else add({18:'redstone',19:'lapis',20:'diamond',21:'emerald'}[v]||'b'+(v==1?2:v));
edit(...r.c,0)}prog=0}}else prog=0;
{let label='';if(r.d)for(const a of animals){const v=a.g.position.clone();v.y+=.7;v.sub(cam.position);const t=v.dot(r.d);if(!a.dead&&t>0&&t<Math.min(5,r.t)&&v.addScaledVector(r.d,-t).length()<.7)label=MOB[a.type]+'  ❤ '+Math.max(0,a.hp)+'/'+HP[a.type]}
for(const q of drops)if(q.o.position.distanceTo(cam.position)<3)label=label||info(q.id).replace('\n',' — ');$('aim').textContent=label}
crack.visible=part>0&&!!r.c;if(crack.visible){crack.position.copy(mark.position);crack.material.map=cracks[Math.min(3,part*4|0)];if(R()<dt*12)burst(mark.position.x,mark.position.y+.5,mark.position.z,COL[get(...r.c)]||0x888888,1)}
if(eating){if(!FOOD[cur()])eating=0;else{eating+=dt;swing=swing||.5;part=eating/1.2;if(part>=1){P.food=Math.min(20,P.food+FOOD[cur()]);dec(inv,sel);eating=0;ui()}}}
for(let i=bits.length-1;i>=0;i--){const b=bits[i];b.v[1]-=14*dt;['x','y','z'].forEach((k,j)=>b.o.position[k]+=b.v[j]*dt);if((b.t-=dt)<0){scene.remove(b.o);bits.splice(i,1)}}
if(P.hp<lastHp)flash=.45;lastHp=P.hp;flash=Math.max(0,flash-dt);$('hurt').style.opacity=flash;
$('bar').style.width=part*80+'px';
swing=Math.max(0,swing-dt*4);{const w=Math.sin(swing*3.14);arm.position.set(.42-w*.05,-.34-w*.05-(eating?Math.abs(Math.sin(eating*18))*.05:0),-.8);arm.rotation.set(-w*.45,0,0)}stepDrops(dt);;
tick+=dt;if(tick>4){tick=0;if(P.food>0)P.food--;else P.hp-=2;if(P.food>12)P.hp=Math.min(20,P.hp+2)}
if(P.hp<=0||P.y<-5){Object.assign(P,{x:28.5,z:43.5,y:SY,vy:0,hp:20,food:20,fall:0});say('Ты погиб. Возрождение в центре карты.');while(hits(P.x,P.y,P.z))P.y++}
{const k=P.hp+'/'+P.food+'/'+defense();if(k!=hud){hud=k;const bar=(v,n)=>Array.from({length:10},(_,i)=>`<img src="${PIX[n]}" width="18" style="opacity:${v>i*2+1?1:v>i*2?.6:.2}">`).join('');
$('stat').innerHTML=(defense()?bar(defense(),2)+'<br>':'')+bar(P.hp,0)+'&nbsp;&nbsp;&nbsp;'+bar(P.food,1)}}
if((msgT-=dt)<0)$('msg').textContent='';
for(const a of [...animals]){const p=a.g.position;label(a);a.tag.visible=!a.dead&&Math.hypot(P.x-p.x,P.y-p.y,P.z-p.z)<10;if(a.hurt>0&&(a.hurt-=dt)<=0&&!a.dead)tint(a,false);
if(a.dead){a.dead-=dt;a.g.rotation.z=Math.min(1.57,(.6-a.dead)*5);if(a.dead<=0){burst(p.x,p.y+.4,p.z,0xeeeeee,14);scene.remove(a.g);animals.splice(animals.indexOf(a),1)}continue}a.t-=dt;a.run-=dt;if(a.t<0){a.t=2+R()*4;a.walk=R()<.6;a.dir+=R()*3-1.5}
if(a.home&&Math.hypot(p.x-a.home[0],p.z-a.home[1])>12)a.dir=Math.atan2(a.home[0]-p.x,a.home[1]-p.z);const far_=Math.hypot(P.x-p.x,P.z-p.z),chase=a.hostile&&far_<18&&Math.abs(P.y-p.y)<6;
if(a.hostile){a.cd-=dt;if(chase&&a.run<=0){a.dir=Math.atan2(P.x-p.x,P.z-p.z);if(far_<1.2&&Math.abs(P.y-p.y)<1.6&&a.cd<0){a.cd=1.2;P.hp-=Math.max(1,Math.round((a.type=='zombie'?4:3)*(1-defense()*.04)))}}if(far_>50){scene.remove(a.g);animals.splice(animals.indexOf(a),1);continue}}
const go=chase&&far_>1||a.walk||a.run>0,v=(a.run>0?3:chase?(a.type=='spider'?2.8:2.1):.8)*dt,nx=p.x+Math.sin(a.dir)*v,nz=p.z+Math.cos(a.dir)*v;
const [rad,tall,nose]=SIZE[a.type];a.vy=a.vy||0;
if(!fits(p.x,p.y,p.z,rad,tall)){p.y+=dt*4;a.vy=0}else{
if(go){const free=y=>nx>1&&nz>1&&nx<W-1&&nz<W-1&&fits(nx,y,nz,rad,tall)&&!get(Math.floor(nx+Math.sin(a.dir)*nose),Math.floor(y+Math.min(1.1,tall-.1)),Math.floor(nz+Math.cos(a.dir)*nose));
if(free(p.y)){p.x=nx;p.z=nz}else if(a.on&&free(p.y+1.1))a.vy=7;else if(a.on)a.dir+=1.6+R()}
a.vy=Math.max(-20,a.vy-22*dt);const ny=p.y+a.vy*dt;a.on=false;
if(fits(p.x,ny,p.z,rad,tall))p.y=ny;else{if(a.vy<0){a.on=true;if(fits(p.x,Math.floor(ny)+1,p.z,rad,tall))p.y=Math.floor(ny)+1}a.vy=0}}
a.g.rotation.y=a.dir;a.legs.forEach((l,i)=>l.rotation.x=go?Math.sin(clock*8+(i==1||i==2?3.14:0))*.5:0)}
spawnT-=dt;if(spawnT<0){spawnT=3;if(animals.filter(a=>a.hostile).length<9){const cave=P.y<height(Math.floor(P.x),Math.floor(P.z))-4;
for(let i=0;i<30;i++){const q=R()*6.3,d=10+R()*18,x=Math.floor(P.x+Math.sin(q)*d),z=Math.floor(P.z+Math.cos(q)*d);if(x<1||z<1||x>W-2||z>W-2||!cave&&(night>.3||far(x,z)<14))continue;
let y=cave?Math.floor(P.y)+4:height(x,z)+1;while(y>1&&!get(x,y-1,z))y--;if(!get(x,y,z)&&!get(x,y+1,z)){animal(R()<.6?'zombie':'spider',[x+.5,y,z+.5]);break}}}}
for(const id in others){const g=others[id],u=g.userData;if(!u.targetPos)continue;const dist=g.position.distanceTo(u.targetPos);if(dist>12)g.position.copy(u.targetPos);else g.position.lerp(u.targetPos,Math.min(1,dt*16));let dy=((u.targetYaw-g.rotation.y+Math.PI)%(Math.PI*2));if(dy<0)dy+=Math.PI*2;dy-=Math.PI;g.rotation.y+=dy*Math.min(1,dt*18);const spd=Math.hypot(g.position.x-u.prevX,g.position.z-u.prevZ)/Math.max(dt,.001);u.prevX=g.position.x;u.prevZ=g.position.z;if(spd>.25){u.walkPhase+=dt*Math.min(16,spd*2.2);const sw=Math.sin(u.walkPhase)*.65;u.legs[0].rotation.x=sw;u.legs[1].rotation.x=-sw;u.arms[0].rotation.x=-sw*.6;u.arms[1].rotation.x=sw*.6}else{u.legs.forEach(l=>l.rotation.x*=Math.max(0,1-dt*12));u.arms.forEach(a=>a.rotation.x*=Math.max(0,1-dt*12))}}clock+=dt;const an=clock/300*6.283,sv=sky.material.uniforms.s.value.set(Math.cos(an),Math.sin(an),.3).normalize(),day=T.MathUtils.smoothstep(sv.y,-.2,.3);
night=day;sun.position.copy(sv);sun.intensity=.6*day;hemi.intensity=.25+.6*day;cm.color.setScalar(.2+.8*day);cm.fog=false;scene.fog.color.setRGB(.04+.66*day,.05+.8*day,.12+.88*day);sky.position.copy(cam.position);clouds.position.x=(clock*.8)%60}
while(hits(P.x,P.y,P.z))P.y++;if(SAVE&&SAVE.inv){SAVE.inv.forEach((v,i)=>inv[i]=v);SAVE.armor.forEach((v,i)=>armor[i]=v);Object.assign(P,SAVE.p);yaw=SAVE.yaw;clock=SAVE.clock}
lastHp=P.hp;
const sent={},pending={};for(const k in chests)sent[k]=JSON.stringify(chests[k]);
let since=WORLD?WORLD.seq:0,busy=false;const others={};
let joined=false,myName=SAVE&&SAVE.name||'';$('nick').value=myName;$('nick').oninput=()=>myName=$('nick').value;
const me=()=>({sid:TAB_ID,name:myName,joined,inv,armor,held:cur()||'',p:{x:P.x,y:P.y,z:P.z,hp:P.hp,food:P.food},yaw,clock});
function player(name){const g=new T.Group(),skin=mat1(0xd9a67e),shirt=mat1(0x3a8f8a),pants=mat1(0x40417a);box(g,skin,.45,.45,.45,0,1.65,0);box(g,mat1(0x5f3c1e),.47,.12,.47,0,1.9,0);box(g,shirt,.55,.7,.3,0,1.05,0);const legs=[],arms=[];for(const e of [-1,1]){box(g,mat1(0x222222),.09,.06,.02,e*.1,1.68,.23);const arm=new T.Group();arm.position.set(e*.37,1.35,0);box(arm,shirt,.17,.7,.2,0,-.3,0);g.add(arm);arms.push(arm);const leg=new T.Group();leg.position.set(e*.13,.7,0);box(leg,pants,.22,.7,.24,0,-.35,0);g.add(leg);legs.push(leg)}const eq=new T.Group();g.add(eq);const hnd=new T.Group();hnd.position.set(-.38,.85,.28);g.add(hnd);g.userData={eq,hnd,legs,arms,eqKey:'',heldKey:'',targetPos:null,targetYaw:0,walkPhase:0,prevX:0,prevZ:0,hasPos:false};const tag=new T.Sprite(new T.SpriteMaterial({map:tex(cv(128,24,c=>{c.fillStyle='#0008';c.fillRect(0,0,128,24);c.fillStyle='#fff';c.font='bold 15px Verdana';c.textAlign='center';c.fillText(name,64,17)}))}));tag.position.y=2.3;tag.scale.set(1.6,.3,1);g.add(tag);scene.add(g);return g}
function updatePlayerGear(g,ar,hd){const u=g.userData,ak=(ar||[]).map(x=>x?x.id:'').join(',');if(u.eqKey!==ak){u.eqKey=ak;u.eq.clear();const A=ar||[];if(A[0]&&ARM[A[0].id])box(u.eq,mat1(ARM[A[0].id].c),.5,.26,.5,0,1.76,0);if(A[1]&&ARM[A[1].id]){const m=mat1(ARM[A[1].id].c);box(u.eq,m,.59,.72,.34,0,1.05,0);for(const e of [-1,1])box(u.eq,m,.2,.32,.23,e*.37,1.24,0)}if(A[2]&&ARM[A[2].id]){const m=mat1(ARM[A[2].id].c);for(const e of [-1,1])box(u.eq,m,.25,.42,.27,e*.13,.5,0)}if(A[3]&&ARM[A[3].id]){const m=mat1(ARM[A[3].id].c);for(const e of [-1,1])box(u.eq,m,.26,.22,.28,e*.13,.12,0)}}const hk=hd||'';if(u.heldKey!==hk){u.heldKey=hk;u.hnd.clear();if(hk){const m=model(hk);m.scale.setScalar(ID[hk]?.55:.65);u.hnd.add(m)}}}
function chestChanges(){for(const k of new Set([...Object.keys(chests),...Object.keys(sent)])){const j=chests[k]?JSON.stringify(chests[k]):null;if(j!==(sent[k]||null)){pending[k]=j&&JSON.parse(j);if(j)sent[k]=j;else delete sent[k]}}}
let boot=null;
let sleepReq=false;const hitsOut=[];
function sync(forceSleep){if(forceSleep)sleepReq=true;if(!WORLD||busy)return;busy=true;chestChanges();const edits=Object.assign({},out),ch=Object.assign({},pending),pkHits=hitsOut.splice(0,hitsOut.length);for(const k in out)delete out[k];for(const k in pending)delete pending[k];
fetch('/sync?sid='+encodeURIComponent(TAB_ID),{method:'POST',body:JSON.stringify({sid:TAB_ID,since,edits,chests:ch,hits:pkHits,sleep:sleepReq,me:me()})}).then(r=>r.json()).then(d=>{sleepReq=false;if(boot&&boot!=d.boot)return location.reload();boot=d.boot;since=d.seq;clock=d.clock;if(d.hits&&d.hits.length){for(const h of d.hits){const def=defense();const taken=Math.max(1,Math.round(h.dmg*(1-def*.04)));P.hp-=taken;P.vy=4.5;P.x+=Math.sin(h.dir)*.8;P.z+=Math.cos(h.dir)*.8;flash=.55;say('Тебя ударил '+(h.by||'игрок')+' (-'+taken+' HP)')}}
remote=true;for(const [kind,k,v] of d.log){if(kind=='e'){const i=+k;edit(i%W,Math.floor(i/(W*W)),Math.floor(i/W)%W,v)}else{if(v){if(chests[k])v.forEach((q,i)=>chests[k][i]=q);else chests[k]=v;sent[k]=JSON.stringify(v)}else{delete chests[k];delete sent[k]}if(open)ui()}}remote=false;
const seen={};for(const q of d.players){seen[q.id]=1;let g=others[q.id];if(g&&g.userData.name!=q.name){scene.remove(g);g=null}if(!g){g=others[q.id]=player(q.name);g.userData.name=q.name;g.position.set(q.p.x,q.p.y,q.p.z);g.rotation.y=q.yaw+Math.PI;g.userData.prevX=q.p.x;g.userData.prevZ=q.p.z}g.userData.targetPos=new T.Vector3(q.p.x,q.p.y,q.p.z);g.userData.targetYaw=q.yaw+Math.PI;updatePlayerGear(g,q.armor,q.held)}
for(const id in others)if(!seen[id]){scene.remove(others[id]);delete others[id]}
const total=d.players.length+(joined?1:0);$('online').textContent='Игроков в сети: '+total;$('who').textContent=d.players.length?'Сейчас играют: '+d.players.map(q=>q.name).join(', '):'Других игроков пока нет'}).catch(()=>{for(const k in edits)if(!(k in out))out[k]=edits[k];for(const k in ch)if(!(k in pending))pending[k]=ch[k];$('online').textContent=$('who').textContent='Нет связи с сервером'}).finally(()=>busy=false)}
setInterval(sync,80);
onbeforeunload=()=>{if(WORLD){chestChanges();navigator.sendBeacon('/sync?sid='+encodeURIComponent(TAB_ID),JSON.stringify({sid:TAB_ID,since,edits:out,chests:pending,me:me()}))}};
ui();step(0);let tickR=0;let last=performance.now();
(function loop(now){const dt=Math.min(.05,Math.max(0,((now||last)-last)/1000));last=now||last;step(dt);ren.clear();ren.render(scene,cam);ren.clearDepth();ren.render(hs,hc);requestAnimationFrame(loop)})();
</script></body></html>"""


DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "les_miry.db")
LOCK = threading.Lock()


def db(sql, *args):
    con = sqlite3.connect(DB)
    with con:
        rows = con.execute(sql, args).fetchall()
    con.close()
    return rows


db("CREATE TABLE IF NOT EXISTS server (id INTEGER PRIMARY KEY, data TEXT)")
rows = db("SELECT data FROM server WHERE id=1")
STATE = json.loads(rows[0][0]) if rows else {"seed": random.randint(1, 2**31 - 1), "edits": {}, "chests": {}, "players": {}, "clock": 60}
LOG = []      # changes since start: (author, kind, key, value)
ONLINE = {}   # who is in the game right now
PENDING_HITS = {}  # target_sid -> list of hit dicts
last_save = last_tick = time.time()
BOOT = uuid.uuid4().hex   # меняется при каждом запуске, чтобы вкладки обновились


def save():
    db("REPLACE INTO server (id, data) VALUES (1, ?)", json.dumps(STATE))


save()


def clean_id(val, fallback):
    s = "".join(ch for ch in str(val or "") if ch.isalnum() or ch in "_-")[:24]
    return s if len(s) >= 4 else fallback


class Site(http.server.BaseHTTPRequestHandler):
    def user(self):
        cookie = SimpleCookie(self.headers.get("Cookie", ""))
        uid = cookie["uid"].value if "uid" in cookie else ""
        return uid if uid.isalnum() else uuid.uuid4().hex[:12]

    def send(self, body, uid=None, kind="text/html"):
        self.send_response(200)
        self.send_header("Content-Type", kind + "; charset=utf-8")
        if uid:
            self.send_header("Set-Cookie", f"uid={uid}; Max-Age=315360000; Path=/; SameSite=Lax")
        self.end_headers()
        self.wfile.write(body.encode("utf-8"))

    def do_GET(self):
        uid = self.user()
        query = self.path.split("?", 1)[1] if "?" in self.path else ""
        params = dict(p.split("=", 1) for p in query.split("&") if "=" in p)
        sid = clean_id(params.get("tab"), uid)
        with LOCK:
            data = {"edits": STATE["edits"], "chests": STATE["chests"], "clock": STATE["clock"]}
            data.update(STATE["players"].get(sid, STATE["players"].get(uid, {})))
            data["clock"] = STATE["clock"]
            world = json.dumps({"seed": STATE["seed"], "seq": len(LOG), "data": data})
        self.send(HTML.replace("/*WORLD*/null", world.replace("<", "\\u003c"), 1), uid)

    def do_POST(self):
        global last_save, last_tick
        size = int(self.headers.get("Content-Length", 0))
        path = self.path.split("?", 1)[0]
        if path != "/sync" or size > 2000000:
            return self.send_error(400)
        uid = self.user()
        msg = json.loads(self.rfile.read(size))
        sid = clean_id(msg.get("sid"), uid)
        with LOCK:
            now = time.time()
            if msg.get("sleep"):
                STATE["clock"] = 60
            elif ONLINE:
                STATE["clock"] += min(now - last_tick, 1)
            last_tick = now
            since = min(max(0, int(msg.get("since", 0))), len(LOG))
            log = [entry[1:] for entry in LOG[since:] if entry[0] != sid]
            for kind, name in (("e", "edits"), ("c", "chests")):
                for key, value in msg[name].items():
                    STATE[name][key] = value
                    LOG.append((sid, kind, key, value))
            me = msg["me"]
            me["name"] = str(me.get("name", "")).strip()[:16]
            STATE["players"][sid] = me
            ONLINE[sid] = now
            for other, seen in list(ONLINE.items()):
                if now - seen > 5:
                    del ONLINE[other]
            for h in (msg.get("hits") or []):
                tgt = str(h.get("target", ""))
                dmg = max(1, min(50, int(h.get("dmg", 1))))
                if tgt and tgt != sid:
                    PENDING_HITS.setdefault(tgt, []).append({"by": me.get("name") or "Игрок " + sid[:4], "dmg": dmg, "dir": float(h.get("dir", 0.0))})
            my_hits = PENDING_HITS.pop(sid, [])
            players = []
            for s in ONLINE:
                p = STATE["players"].get(s)
                if s != sid and p and p.get("joined"):
                    players.append({"id": s, "name": p["name"] or "Игрок " + s[:4], "p": p["p"], "yaw": p["yaw"], "armor": p.get("armor", [None, None, None, None]), "held": p.get("held", "")})
            reply = json.dumps({"seq": len(LOG), "log": log, "players": players, "hits": my_hits, "clock": STATE["clock"], "boot": BOOT})
            if now - last_save > 1 or msg["edits"] or msg["chests"]:
                save()
                last_save = now
        self.send(reply, kind="application/json")

    def log_message(self, *args):
        pass


def local_ip():
    probe = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        probe.connect(("10.255.255.255", 1))
        return probe.getsockname()[0]
    except OSError:
        return "127.0.0.1"
    finally:
        probe.close()


try:
    server = http.server.ThreadingHTTPServer(("0.0.0.0", 8765), Site)
except OSError:
    raise SystemExit("Сервер уже запущен: нажми Stop в Thonny и запусти снова.")
print("Ты заходи сюда:   http://127.0.0.1:8765")
print(f"Друзья в твоём Wi-Fi: http://{local_ip()}:8765")
webbrowser.open("http://127.0.0.1:8765")
server.serve_forever()
