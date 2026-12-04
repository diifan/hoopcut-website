'use strict';
const search=document.getElementById('guide-search');
search.addEventListener('input',()=>{const q=search.value.toLowerCase().trim();let count=0;document.querySelectorAll('.hub-item').forEach(a=>{a.hidden=!a.querySelector('b').textContent.toLowerCase().includes(q);if(!a.hidden)count++});document.querySelectorAll('.hub-group').forEach(g=>g.hidden=![...g.querySelectorAll('.hub-item')].some(a=>!a.hidden));document.getElementById('result-count').textContent=count?`${count} guides`:'No matching guides. Try a different keyword.'});
