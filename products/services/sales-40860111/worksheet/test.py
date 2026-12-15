import pathlib,subprocess,json,hashlib,re
p=pathlib.Path(__file__).parent
html=(p/'worksheet.html').read_text()
ex=html.split('autocomplete="off">')[1].split('</textarea>')[0]
A=[(1000*i,i*i) for i in range(1,11)]
B=[(1010*i,i*i+3*i) for i in range(1,11)]
def sums(v):return [sum(x) for x in zip(*v)]
g,r=sums(A);h,t=sums(B)
expected=[g-r,h-t,h-g,t-r,h-t-g+r]
ten='\n'.join(f'{k},C{i},{x},{y}' for k,v in [('A',A),('B',B)] for i,(x,y) in enumerate(v))
tests=[ex,ten,ex+'\nA,Shop,1,2',ex.replace('B,Shop','B,Other'),ex.replace('30000','3.2'),ten+'\nA,X,1,2\nB,X,1,2','A,X,1,3\nB,X,0,5']
js="""const fs=require('fs'),src=fs.readFileSync(0,'utf8'),dom={run:{},data:{},out:{}};
const document={getElementById:k=>dom[k]};
"""+html.split('<script>')[1].split('</script>')[0]+"""
console.log(JSON.stringify(JSON.parse(src).map(s=>{data.value=s;data.oninput();if(out.value!=='')throw Error();dom.run.onclick();return out.value})))"""
v=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(tests),text=True))
assert 'Σ | 960000 | 955000 | 120000 | 125000 | -5000' in v[0] and 'Web — Which' in v[0]
assert 'Σ | '+' | '.join(map(str,expected)) in v[1] and 'No net decline' in v[1]
assert all(x.startswith(('Check values','Match 1')) for x in v[2:6])
assert 'Σ | -2 | -5 | -1 | 2 | -3' in v[6]
assert "default-src 'none'" in html and not re.search(r'(?i)https?:|fetch\(|XMLHttpRequest|WebSocket|src=|href=|localStorage',html)
print(json.dumps(dict(hash=hashlib.sha256(html.encode()).hexdigest(),outputs=v,independent=expected,limits='Fictional. Node DOM stub and static network inspection only. No browser test.'),ensure_ascii=False,indent=2))