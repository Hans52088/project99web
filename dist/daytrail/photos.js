const viewer=document.createElement('dialog');
viewer.className='viewer';
viewer.setAttribute('aria-label','放大操作畫面');
viewer.innerHTML='<div class="photoHead"><button class="toggle" aria-pressed="false">隱藏標示</button><button class="scale">放大 2 倍</button><button class="close">關閉</button></div><div class="inside"></div>';
document.body.append(viewer);
const inside=viewer.querySelector('.inside'),scale=viewer.querySelector('.scale');
function toggle(el,off){
 const host=el.closest('.gallery,dialog');
 host.classList.toggle('unmarked',off);
 el.setAttribute('aria-pressed',String(off));
 el.textContent=off?'顯示標示':'隱藏標示';
}
document.addEventListener('click',e=>{
 const btn=e.target.closest('button');
 if(!btn)return;
 if(btn.matches('.toggle'))toggle(btn,btn.getAttribute('aria-pressed')!=='true');
 if(btn.matches('.zoom')){
  const phone=btn.firstElementChild.cloneNode(true);
  phone.querySelector('img').loading='eager';
  inside.replaceChildren(phone,btn.nextElementSibling.cloneNode(true));
  toggle(viewer.querySelector('.toggle'),!!btn.closest('.unmarked'));
  scale.textContent='放大 2 倍';
  inside.classList.remove('large');
  viewer.showModal();
  inside.scrollTo(0,0);
 }
});
scale.onclick=()=>{const big=inside.classList.toggle('large');scale.textContent=big?'符合寬度':'放大 2 倍';if(!big)inside.scrollLeft=0};
viewer.querySelector('.close').onclick=()=>viewer.close();
viewer.addEventListener('click',e=>{if(e.target===viewer)viewer.close()});
viewer.onclose=()=>inside.replaceChildren();
