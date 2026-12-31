const csvBox=document.getElementById('csv'), choice=document.getElementById('file'), runCheck=document.getElementById('run'), report=document.getElementById('result');
let revision=0;
const pending='Run the check on this text. / Vérifiez ce texte.';
csvBox.oninput=()=>{revision++;choice.value='';runCheck.disabled=false;report.textContent=pending};
runCheck.onclick=()=>{if(!runCheck.disabled)report.textContent=JSON.stringify(check(csvBox.value),null,2)};
choice.onchange=async e=>{
 const file=e.target.files[0], id=++revision;
 if(!file){runCheck.disabled=false;report.textContent=pending;return}
 csvBox.value='';runCheck.disabled=true;report.textContent='Reading file… / Lecture du fichier…';
 try{const value=await file.text();if(id!==revision)return;csvBox.value=value;report.textContent=pending}
 catch{if(id!==revision)return;choice.value='';report.textContent='Read failed. Choose again or paste CSV. / Échec de lecture. Réessayez ou collez le CSV.'}
 finally{if(id===revision)runCheck.disabled=false}
};