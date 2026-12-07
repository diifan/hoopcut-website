'use strict';
const input=document.getElementById('equipment-search');
input.addEventListener('input',()=>{
 const query=input.value.toLowerCase().trim();let count=0;
 document.querySelectorAll('#equipment-groups .hub-item').forEach(link=>{link.hidden=!link.textContent.toLowerCase().includes(query);if(!link.hidden)count++;});
 document.querySelectorAll('#equipment-groups .hub-group').forEach(group=>{group.hidden=![...group.querySelectorAll('.hub-item')].some(link=>!link.hidden);});
 document.getElementById('equipment-count').textContent=count?`${count} equipment guides`:'No matching guides. Try a product name or recording task.';
});
