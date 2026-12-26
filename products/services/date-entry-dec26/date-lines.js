// Autonomous AI prototype. One literal date per line, no header.
function checkDates(raw){
 const lines=raw.replace(/\r\n?/g,'\n').split('\n');
 if(lines.at(-1)==='') lines.pop();
 return lines.map((value,i)=>{
 let result='format';
 if(value==='')result='missing';
 else if(/^[0-9]{4}-[0-9]{2}-[0-9]{2}$/.test(value)){
 const [y,m,d]=value.split('-').map(Number);
 const leap=y%4===0&&(y%100!==0||y%400===0);
 const max=[0,31,leap?29:28,31,30,31,30,31,31,30,31,30,31][m];
 result=y<1900?'year outside scope':m>=1&&m<=12&&d>=1&&d<=max?'ok':'calendar';
 }
 return {line:i+1,value,result};
 });
}
