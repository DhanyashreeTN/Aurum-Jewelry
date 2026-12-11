// Customer pages: home, shop, product, cart, checkout, orders, login/register
const PHOTO={
  gold:'https://d25g9z9s77rn4i.cloudfront.net/uploads/product/1181/1671099697_00ececa2145ecf1ea94a.png?id=2EZzhpui',
  silver:'https://balajijeweller.com/cdn/shop/files/4_d613e6c1-c039-4ca2-9c1a-961fefd2a1c7.png?v=1780141927&width=1100',
  diamond:'https://www.ritani.com/cdn-cgi/image/width%3D3840%2Cquality%3D90/https%3A/mp20-assets.ritani.com/cms/JM_Banner_Mobile_4538a15f38/JM_Banner_Mobile_4538a15f38.webp'
};
function categoryPhoto(slug){return PHOTO[slug]||PHOTO.gold}
const views={
home:async()=>{const ps=await api('/products?sort=new');
  app.innerHTML=`<section class="hero"><div class="hero-copy"><span class="eyebrow">THE ART OF FINE JEWELLERY</span><h1>Jewellery that outlives the moment</h1><p>Discover beautifully crafted gold, sterling silver and diamond pieces for every celebration and every day.</p><a class="btn" href="#/shop">Explore the collection</a></div><div class="hero-visual"><img src="/images/hero-jewelry.png" alt="Elegant gold necklace and matching earrings on champagne silk"></div></section>
  <div class="section-heading"><div><span class="eyebrow dark">CURATED FOR YOU</span><h2>Shop by category</h2></div><a class="text-link" href="#/shop">View all collections →</a></div><div class="grid category-grid">${cats.map(c=>`<a class="cat" href="#/shop?cat=${c.slug}"><img src="${categoryPhoto(c.slug)}" onerror="this.onerror=null;this.src='/img/${c.slug}-1-1.svg'" alt="${esc(c.name)} jewellery"><div><h3>${esc(c.name)}</h3><span>${esc(c.blurb)}</span></div></a>`).join('')}</div>
  <div class="section-heading"><div><span class="eyebrow dark">JUST ARRIVED</span><h2>New arrivals</h2></div><a class="text-link" href="#/shop?sort=new">Shop all new arrivals →</a></div><div class="grid">${ps.slice(0,8).map(pcard).join('')}</div>`},
shop:async q=>{const p=new URLSearchParams(Object.entries(q).filter(([,v])=>v!==''));const ps=await api('/products?'+p);
  const heading=q.q?'Search results':(cats.find(c=>c.slug===q.cat)||{name:'All jewellery'}).name;
  app.innerHTML=`<div class="shop-heading"><div><span class="eyebrow dark">THE COLLECTION</span><h1>${esc(heading)}</h1><p class="muted">Find a piece that feels unmistakably yours.</p></div><span class="result-count">${ps.length} ${ps.length===1?'piece':'pieces'}</span></div>
  <form class="filters filter-panel" id="fl"><label>Category<select name="cat"><option value="">All categories</option>${cats.map(c=>`<option value="${c.slug}" ${q.cat==c.slug?'selected':''}>${esc(c.name)}</option>`).join('')}</select></label>
  <label>Search<input name="q" placeholder="Try necklace, ring..." value="${esc(q.q||'')}"></label>
  <label>Minimum price<input name="min" type="number" min="0" step="1" placeholder="₹ Min" value="${esc(q.min||'')}"></label>
  <label>Maximum price<input name="max" type="number" min="0" step="1" placeholder="₹ Max" value="${esc(q.max||'')}"></label>
  <label>Availability<select name="available"><option value="">All items</option><option value="1" ${q.available==='1'?'selected':''}>In stock only</option></select></label>
  <label>Sort by<select name="sort">${[['','Featured'],['low','Price: low to high'],['high','Price: high to low'],['new','Newest'],['name','Name: A to Z']].map(o=>`<option value="${o[0]}" ${q.sort==o[0]?'selected':''}>${o[1]}</option>`).join('')}</select></label>
  <div class="filter-actions"><button type="submit">Apply filters</button><a class="btn btn-light" href="#/shop">Clear all</a></div><div id="filter-error" role="alert"></div></form>
  ${ps.length?`<div class="grid">${ps.map(pcard).join('')}</div>`:'<div class="empty-state"><h3>No jewellery found</h3><p>Try a wider price range or remove one of your filters.</p><a class="btn" href="#/shop">Clear filters</a></div>'}`;
  $('#fl').onsubmit=e=>{e.preventDefault();const f=Object.fromEntries(new FormData(e.target));const min=f.min===''?null:Number(f.min),max=f.max===''?null:Number(f.max);if((min!==null&&(!Number.isFinite(min)||min<0))||(max!==null&&(!Number.isFinite(max)||max<0))){$('#filter-error').innerHTML='<p class="filter-error">Enter valid non-negative prices.</p>';return}if(min!==null&&max!==null&&min>max){$('#filter-error').innerHTML='<p class="filter-error">Minimum price cannot be greater than maximum price.</p>';return}const params=new URLSearchParams(Object.entries(f).filter(([,v])=>v!==''));location.hash='#/shop?'+params.toString()}},
p:async(q,id)=>{const p=await api('/products/'+id);window.cur=p;
  app.innerHTML=`<div class="detail"><div><div class="main"><img id="big" src="${esc(p.images[0])}" onerror="this.onerror=null;this.src='/img/${esc(p.cat_slug)}-1-1.svg'" alt="${esc(p.name)}"></div><div class="thumbs">${p.images.map((s,i)=>`<img src="${esc(s)}" onerror="this.onerror=null;this.src='/img/${esc(p.cat_slug)}-1-1.svg'" class="${i?'':'on'}" onclick="big.src=this.src;document.querySelectorAll('.thumbs img').forEach(x=>x.classList.remove('on'));this.classList.add('on')" alt="">`).join('')}</div></div>
  <div><a class="muted" href="#/shop?cat=${p.cat_slug}">${esc(p.category)}</a><h1>${esc(p.name)}</h1><div class="price" style="font-size:1.6rem">${INR(p.price)}</div><p>${esc(p.description)}</p>
  <p class="muted">Weight: ${esc(p.weight||'—')} · ${p.stock>0?(p.stock<=3?'Only '+p.stock+' left':'In stock'):'Out of stock'}</p>
  <button ${p.stock<1?'disabled':''} onclick="addCart(${p.id},cur.name,cur.price,cur.images[0])">Add to cart</button> <button class="alt" style="color:var(--ink)" onclick="toggleWish(${p.id},event)">${wish.has(p.id)?'♥ In wishlist':'♡ Wishlist'}</button></div></div>`},
wishlist:async()=>{if(!user)return location.hash='#/login';const ps=await api('/wishlist');app.innerHTML=`<h2>Your wishlist</h2>${ps.length?`<div class="grid">${ps.map(pcard).join('')}</div>`:'<p>Nothing saved yet.</p>'}`},
cart:async()=>{const t=cart.reduce((a,i)=>a+i.price*i.qty,0);
  app.innerHTML=`<h2>Your cart</h2>${cart.length?`<div class="tw"><table><tr><th></th><th>Item</th><th>Price</th><th>Qty</th><th></th></tr>${cart.map((i,k)=>`<tr><td><img src="${esc(i.img)}" width="56" alt=""></td><td>${esc(i.name)}</td><td>${INR(i.price)}</td><td><input type="number" min="1" max="20" value="${i.qty}" style="width:60px" onchange="cart[${k}].qty=Math.max(1,+this.value||1);saveCart();route()"></td><td><button class="alt" style="color:var(--ink)" onclick="cart.splice(${k},1);saveCart();route()">Remove</button></td></tr>`).join('')}</table></div>
  <h3>Total: ${INR(t)}</h3><a class="btn" href="#/checkout">Checkout</a>`:'<p>Your cart is empty. <a href="#/shop">Start shopping</a></p>'}`},
checkout:async()=>{if(!user){location.hash='#/login';return}if(!cart.length){location.hash='#/cart';return}
  const t=cart.reduce((a,i)=>a+i.price*i.qty,0);
  app.innerHTML=`<h2>Checkout — ${INR(t)}</h2><form class="f" id="co"><label>Delivery address<textarea name="address" rows="3" required minlength="10"></textarea></label><label>Phone<input name="phone" type="tel" required pattern="\\+?\\d{10,14}"></label>
  <h3>Payment (test mode)</h3><div class="muted">Use card 4242 4242 4242 4242, any future expiry, any CVV.</div><label>Card number<input name="card" inputmode="numeric" placeholder="4242 4242 4242 4242" required></label>
  <div style="display:flex;gap:10px"><label>Expiry<input name="exp" placeholder="MM/YY" required pattern="\\d{2}/\\d{2}"></label><label>CVV<input name="cvv" required pattern="\\d{3,4}" type="password"></label></div><div id="e"></div><button>Pay ${INR(t)}</button></form>`;
  $('#co').onsubmit=async e=>{e.preventDefault();const f=Object.fromEntries(new FormData(e.target));
    try{const o=await api('/orders','POST',{address:f.address,phone:f.phone,card:f.card,items:cart.map(i=>({id:i.id,qty:i.qty}))});cart=[];saveCart();
      app.innerHTML=`<div class="ok"><h2>Order confirmed 🎉</h2>Order #${o.id} · ${INR(o.total)} paid (test payment). <p><a href="#/orders">View my orders</a></p></div>`}catch(x){$('#e').innerHTML=errBox(x)}}},
orders:async()=>{if(!user)return location.hash='#/login';const os=await api('/orders');
  app.innerHTML=`<h2>Order history</h2>${os.length?os.map(o=>`<div class="card in" style="margin-bottom:12px"><b>Order #${o.id}</b> · ${esc(o.created)} · <b>${esc(o.status)}</b> · ${INR(o.total)}<div class="muted">${o.items.map(i=>esc(i.name)+' × '+i.qty).join(', ')}</div><div class="muted">${esc(o.payment)}</div></div>`).join(''):'<p>No orders yet.</p>'}`},
login:async()=>{authForm(false)},register:async()=>{authForm(true)},
admin:async(q)=>adminView(q.tab||'products')};

function authForm(reg){
  app.innerHTML=`<div class="auth-wrap">
  <img class="bg-gem g1" src="${PHOTO.gold}" alt=""><img class="bg-gem g2" src="${PHOTO.silver}" alt=""><img class="bg-gem g3" src="${PHOTO.diamond}" alt="">
  <div class="auth-card">
    <div class="auth-art"><img src="${reg?PHOTO.gold:PHOTO.diamond}" onerror="this.onerror=null;this.src='/img/diamond-1-1.svg'" alt="Fine jewellery product photography"><div class="art-shade"></div>
      <div class="art-text"><span class="eyebrow">Aurum Jewelry</span><h2>${reg?'Begin your collection':'Welcome back'}</h2>
      <p>${reg?'Create an account to save favourites, track orders and enjoy a faster checkout.':'Sign in to view your wishlist, orders and exclusive offers.'}</p>
      <ul><li>◆ BIS hallmarked gold</li><li>◆ Certified diamonds</li><li>◆ Secure test-mode payments</li></ul></div></div>
    <div class="auth-form"><h2>${reg?'Create account':'Sign in'}</h2><p class="muted">${reg?'It only takes a minute.':'Enter your details to continue.'}</p>
    <form class="f" id="au">${reg?'<label>Full name<input name="name" required minlength="2" autocomplete="name" placeholder="Your name"></label>':''}
      <label>Email<input name="email" type="email" required autocomplete="email" placeholder="you@example.com"></label>
      <label>Password<input name="password" type="password" required minlength="6" autocomplete="${reg?'new-password':'current-password'}" placeholder="At least 6 characters"></label>
      <div id="e"></div><button class="auth-btn">${reg?'Create account':'Sign in'}</button></form>
    <p class="switch">${reg?'Already have an account? <a href="#/login">Sign in</a>':'New to Aurum Jewelry? <a href="#/register">Create an account</a>'}</p>
    ${reg?'':'<div class="demo"><b>Demo logins</b><br>Customer: customer@test.com / Test@123<br>Admin: admin@jewels.com / Admin@123</div>'}</div></div></div>`;
  $('#au').onsubmit=async e=>{e.preventDefault();try{const d=await api(reg?'/register':'/login','POST',Object.fromEntries(new FormData(e.target)));token=d.token;user=d.user;localStorage.tok=token;localStorage.usr=JSON.stringify(user);await loadWish();nav();location.hash=user.role=='admin'?'#/admin':'#/'}catch(x){$('#e').innerHTML=errBox(x)}}}
