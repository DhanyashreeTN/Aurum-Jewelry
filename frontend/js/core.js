// Shared state, API helper, navigation, wishlist & cart helpers
const $=s=>document.querySelector(s),app=$('#app'),INR=n=>'₹'+Number(n).toLocaleString('en-IN');
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
let token=localStorage.tok||'',user=JSON.parse(localStorage.usr||'null'),cart=JSON.parse(localStorage.cart||'[]'),wish=new Set(),cats=[];
const saveCart=()=>{localStorage.cart=JSON.stringify(cart);nav()};
function toast(m){const t=$('#toast');t.textContent=m;t.style.display='block';setTimeout(()=>t.style.display='none',2200)}
async function api(path,method='GET',body){
  const r=await fetch('/api'+path,{method,headers:{'Content-Type':'application/json',Authorization:'Bearer '+token},body:body?JSON.stringify(body):undefined});
  const d=await r.json();if(!r.ok)throw new Error(d.error||'Request failed');return d}
const errBox=e=>`<div class="err">${esc(e.message)}</div>`;
function nav(){const n=cart.reduce((a,i)=>a+i.qty,0);
  $('#nav').innerHTML=`<a href="#/shop">All</a>`+cats.map(c=>`<a href="#/shop?cat=${c.slug}">${esc(c.name.split(' ')[0])}</a>`).join('')+
  `<a href="#/wishlist">♥ Wishlist</a><a href="#/cart">Cart (${n})</a>`+(user?`${user.role=='admin'?'<a href="#/admin">Admin</a>':''}<a href="#/orders">Orders</a><a href="#" onclick="logout()">Logout (${esc(user.name.split(' ')[0])})</a>`:'<a href="#/login">Login</a>')}
async function logout(){try{await api('/logout','POST')}catch{}token='';user=null;localStorage.removeItem('tok');localStorage.removeItem('usr');wish=new Set();nav();location.hash='#/'}
async function loadWish(){wish=new Set();if(user)try{(await api('/wishlist')).forEach(p=>wish.add(p.id))}catch{}}
async function toggleWish(id,ev){ev.preventDefault();if(!user){location.hash='#/login';return}
  try{wish.has(id)?(await api('/wishlist/'+id,'DELETE'),wish.delete(id)):(await api('/wishlist/'+id,'POST'),wish.add(id));route()}catch(e){toast(e.message)}}
function addCart(id,name,price,img){const i=cart.find(x=>x.id==id);i?i.qty++:cart.push({id,name,price,img,qty:1});saveCart();toast('Added to cart')}
const pcard=p=>`<div class="card"><a href="#/p/${p.id}"><img src="${esc(p.images[0]||'')}" onerror="this.onerror=null;this.src='/img/${esc(p.cat_slug||'gold')}-1-1.svg'" alt="${esc(p.name)}" loading="lazy"><div class="in"><div>${esc(p.name)}</div><div class="muted">${esc(p.category)}${p.weight?' · '+esc(p.weight):''}</div><div class="price">${INR(p.price)}</div></div></a>
<button class="heart" aria-label="Wishlist" onclick="toggleWish(${p.id},event)">${wish.has(p.id)?'♥':'♡'}</button></div>`;
