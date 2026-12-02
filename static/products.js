const products=[
 {name:'Наушники Studio Pro',type:'Аудио',price:'18 990 ₽',old:'22 490 ₽',rating:'4.9',reviews:'284',badge:'Хит',image:'photo-1505740420928-5e560c06d30e'},
 {name:'Смартфон Nova X',type:'Смартфоны',price:'74 990 ₽',rating:'4.8',reviews:'196',badge:'',image:'photo-1511707171634-5f897ff02aa9'},
 {name:'Ноутбук Air 14',type:'Ноутбуки',price:'119 990 ₽',rating:'4.9',reviews:'142',badge:'Новинка',image:'photo-1496181133206-80ce9b88a853'},
 {name:'Часы Pulse Pro',type:'Умные часы',price:'24 990 ₽',rating:'4.7',reviews:'98',badge:'',image:'photo-1523275335684-37898b6baf30'},
 {name:'Планшет View 11',type:'Планшеты',price:'42 990 ₽',rating:'4.8',reviews:'87',badge:'Новинка',image:'photo-1544244015-0df4b3ffc6b0'},
 {name:'Клавиатура Mech 75',type:'Аксессуары',price:'12 490 ₽',old:'14 990 ₽',rating:'4.8',reviews:'63',badge:'−17%',image:'photo-1587829741301-dc798b83add3'},
 {name:'Наушники Air Buds',type:'Аудио',price:'9 990 ₽',rating:'4.6',reviews:'321',badge:'',image:'photo-1606220945770-b5b6c2c55bf1'},
 {name:'Камера Action 4K',type:'Фото и видео',price:'31 990 ₽',rating:'4.7',reviews:'55',badge:'',image:'photo-1516035069371-29a1b244cc32'}
];
function productCard(p){return `<article class="product-card"><a href="product.html" class="product-image">${p.badge?`<span class="badge ${p.badge==='Новинка'?'blue':''}">${p.badge}</span>`:''}<img src="https://images.unsplash.com/${p.image}?auto=format&fit=crop&w=600&q=80" alt="${p.name}"></a><button class="quick-add" data-add aria-label="Добавить ${p.name}">+</button><div class="product-info"><div class="product-category">${p.type}</div><h3><a href="product.html">${p.name}</a></h3><div class="rating">★★★★★ <small>${p.rating} (${p.reviews})</small></div><div class="price-row"><span class="price">${p.price}</span>${p.old?`<span class="old-price">${p.old}</span>`:''}</div></div></article>`}
const home=document.querySelector('#products-home');if(home)home.innerHTML=products.slice(0,4).map(productCard).join('');
const listing=document.querySelector('#catalog-products');if(listing)listing.innerHTML=products.map(productCard).join('');
const related=document.querySelector('#related-products');if(related)related.innerHTML=products.slice(1,5).map(productCard).join('');
