const q=document.querySelector('input'),statusLine=document.querySelector('#count');
function update(){
 const words=q.value.trim().toLowerCase().split(/\s+/);
 let n=0;
 document.querySelectorAll('.card').forEach(card=>{
   let matches=0;
   card.querySelectorAll('.row').forEach(row=>{
    row.hidden=!words.every(w=>(card.querySelector('h2').textContent+row.dataset.words).toLowerCase().includes(w));
    if(!row.hidden)matches++;
   });
   card.hidden=!matches;n+=matches;
 });
 statusLine.textContent=!q.value?'所有操作說明':n?'找到 '+n+' 篇說明':'找不到相符的說明，請試試「定位」或「共享」';
}
q.addEventListener('input',update);
document.querySelectorAll('.chips a').forEach(a=>a.onclick=()=>{q.value='';update()});
update();
