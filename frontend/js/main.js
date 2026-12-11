// Router and app start-up
async function route(){const [path,qs]=(location.hash.slice(1)||'/').split('?'),q=Object.fromEntries(new URLSearchParams(qs||'')),seg=path.split('/').filter(Boolean);
  const name=seg[0]||'home';window.scrollTo(0,0);
  try{await (views[name]||views.home)(q,seg[1])}catch(e){app.innerHTML=errBox(e)}}
(async()=>{try{cats=await api('/categories');if(token)try{user=await api('/me')}catch{token='';user=null}await loadWish()}catch{}nav();route()})();
addEventListener('hashchange',route);
