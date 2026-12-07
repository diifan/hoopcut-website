'use strict';
const input=document.getElementById('equipment-search'),sport=document.getElementById('equipment-sport'),family=document.getElementById('equipment-family');
function filterGuides(){
 const query=input.value.toLowerCase().trim();let count=0;
 document.querySelectorAll('#equipment-groups .hub-item').forEach(link=>{
  const matchesText=link.textContent.toLowerCase().includes(query),matchesSport=!sport?.value||link.dataset.sport===sport.value,matchesFamily=!family?.value||link.dataset.family===family.value;
  link.hidden=!(matchesText&&matchesSport&&matchesFamily);if(!link.hidden)count++;
 });
 document.querySelectorAll('#equipment-groups .hub-group').forEach(group=>{group.hidden=![...group.querySelectorAll('.hub-item')].some(link=>!link.hidden);});
 document.getElementById('equipment-count').textContent=count?`${count} equipment guides`:'No matching guides. Try another sport, type or keyword.';
}
input.addEventListener('input',filterGuides);sport?.addEventListener('change',filterGuides);family?.addEventListener('change',filterGuides);
