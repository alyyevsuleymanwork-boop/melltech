const menu=document.querySelector('.menu-toggle'),nav=document.querySelector('.nav'),notice=document.querySelector('.notice');
if(menu)menu.addEventListener('click',()=>nav.classList.toggle('open'));
function toast(message){if(!notice)return;notice.textContent=message;notice.classList.add('show');clearTimeout(window.toastTimer);window.toastTimer=setTimeout(()=>notice.classList.remove('show'),2200)}
document.querySelectorAll('[data-add]').forEach(button=>button.addEventListener('click',()=>{const count=document.querySelector('.cart-count');if(count)count.textContent=Number(count.textContent)+1;toast('Добавлено в корзину')}));
document.querySelectorAll('[data-demo]').forEach(button=>button.addEventListener('click',()=>toast(button.dataset.demo||'Эта функция появится позже')));
const overlay=document.querySelector('.search-overlay');document.querySelectorAll('[data-search]').forEach(button=>button.addEventListener('click',()=>overlay?.classList.add('open')));document.querySelector('.search-close')?.addEventListener('click',()=>overlay?.classList.remove('open'));overlay?.addEventListener('click',e=>{if(e.target===overlay)overlay.classList.remove('open')});
document.querySelectorAll('form[data-demo-form]').forEach(form=>form.addEventListener('submit',e=>{e.preventDefault();toast('Спасибо! Форма работает в демо-режиме.');form.reset()}));
