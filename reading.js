'use strict';
const saveButton=document.querySelector('[data-id]');
const articleId=saveButton.dataset.id;
function showSaved(){
  const saved=localStorage.getItem('saved:'+articleId)==='1';
  saveButton.textContent=saved?'★ Saved':'☆ Save';
  saveButton.setAttribute('aria-pressed',String(saved));
}
try {
  localStorage.setItem('read:'+articleId,'1');
  showSaved();
  saveButton.onclick=()=>{
    try {
      localStorage.setItem('saved:'+articleId,saveButton.getAttribute('aria-pressed')==='true'?'0':'1');
      showSaved();
    } catch {saveButton.textContent='Storage unavailable';}
  };
} catch {saveButton.hidden=true;}
