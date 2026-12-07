'use strict';
const form=document.getElementById('cost-form');
if(form){
 const ids=['hardware','monthly','extra','months'];
 function update(){
  const fields=ids.map(id=>document.getElementById('cost-'+id));
  const values=fields.map(el=>el.value===''?NaN:Number(el.value));
  const [upfront,monthly,extra,months]=values;
  const valid=values.every(Number.isFinite)&&upfront>=0&&monthly>=0&&extra>=0&&Number.isInteger(months)&&months>=1&&months<=120;
  const output=document.getElementById('cost-output'),note=document.getElementById('cost-explanation');
  if(!valid){output.textContent='Enter your quote';note.textContent='Use non-negative amounts and a whole number of months from 1 to 120.';return;}
  const total=upfront+extra+monthly*months;
  if(!Number.isFinite(total)){output.textContent='Check the amounts';note.textContent='The total is too large to calculate.';return;}
  output.textContent=new Intl.NumberFormat('en-US',{style:'currency',currency:document.getElementById('cost-currency').value}).format(total);
  note.textContent=`${upfront} upfront + ${extra} accessories + ${monthly} × ${months} months. Taxes and unquoted fees are not included.`;
 }
 form.addEventListener('input',update);form.addEventListener('change',update);form.addEventListener('submit',e=>e.preventDefault());
}
