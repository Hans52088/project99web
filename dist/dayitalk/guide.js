const $=s=>document.querySelector(s),all=s=>[...document.querySelectorAll(s)]
const articles=all('article'),find=$('#find'),menu=$('#menu'),dlg=$('dialog')
function toggle(show){document.body.classList.toggle('open',show);menu.setAttribute('aria-expanded',show);menu.textContent=show?'關閉目錄':'目錄與搜尋';if(show)find.focus()}
menu.onclick=()=>toggle(!document.body.classList.contains('open'))
function search(){
 const q=find.value.toLowerCase().trim().split(/\s+/).filter(Boolean)
 let count=0
 all('nav section a').forEach((a,i)=>{a.hidden=!q.every(w=>articles[i].textContent.toLowerCase().includes(w));if(!a.hidden)count++})
 all('nav section').forEach(el=>el.hidden=!el.querySelector('a:not([hidden])'))
 $('#hits').textContent=q.length?(count?'找到 '+count+' 篇教學':'找不到教學，請試「匯入」或「鍵盤」。'):''
}
find.oninput=search
find.onkeydown=e=>{if(e.key==='Enter')$('nav section a:not([hidden])')?.click()}
function render(){
 const p=articles.find(a=>a.id===location.hash.slice(1))||$('#home')
 if(p.id==="home"&&find.value){find.value="";search()}
 for(const a of [...articles,$('#home')])a.hidden=a!==p
 document.title=(p.id==='home'?'iOS 操作手冊':p.querySelector('h1').textContent)+'｜易說 Dayi Talk'
 all('nav a').forEach(a=>a.classList.toggle('active',a.hash==='#'+p.id))
 toggle(false);window.scrollTo(0,0)
 if(!find.value){const a=$('nav a.active');if(a)$('#side').scrollTop=a.offsetTop-150}
}
window.onhashchange=render
all('a').forEach(a=>a.addEventListener('click',()=>{if(location.hash===a.hash)render()}))
document.addEventListener('keydown',e=>{if(e.key==='Escape')toggle(false)})
for(const b of all('.zoom'))b.onclick=()=>{
 const src=b.querySelector('img'),target=dlg.querySelector('img')
 target.src=src.src;target.alt=src.alt;target.className=''
 dlg.querySelector('p').textContent=src.alt+' · 點圖切換原尺寸'
 dlg.showModal();dlg.scrollTo(0,0)
}
dlg.querySelector('img').onclick=e=>e.target.classList.toggle('full')
dlg.onclick=e=>{if(e.target===dlg)dlg.close()}
const states=[['code97','人　→　a'],['code110','人 ＋ 魚　→　an'],['code116','人 ＋ 魚 ＋ 糸　→　ant'],['base','已送出「你」']]
all('.keys button').forEach((b,i)=>b.onclick=()=>{
 let [name,label]=states[i];$('#demoPic').src='img/'+name+'.png';$('#demoPic').alt=label;$('.sample').textContent=label
 all('.keys button').forEach((k,n)=>k.classList.toggle('on',n===i))
})
render()
$('#keyfilter').oninput=e=>{
 const q=e.target.value.trim().toLowerCase()
 let count=0
 all('tbody tr').forEach(row=>{
 row.hidden=!([...row.cells].some(cell=>cell.textContent.toLowerCase().includes(q)))
 if(!row.hidden)count++
 })
 $('#keycount').textContent=count?'共 '+count+' 鍵':'找不到按鍵，請改用字根或清除搜尋。'
}
