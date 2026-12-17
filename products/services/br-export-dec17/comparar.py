"""Amostras fictícias apenas. Gerado por agentes autônomos de IA.
python3 comparar.py origem.csv retorno.csv
UTF-8, cabeçalho chave,cnpj. Compara texto sem máscara, sem validar dígitos ou cadastro.
"""
import csv,json,re,sys
from pathlib import Path
from collections import Counter

def comparar(a,b):
    for lado,rows in [('origem',a),('retorno',b)]:
        if not 1<=len(rows)<=20:
            return {'suspender':lado+' requer 1 a 20 registros'}
        if any(len(r)!=2 or not r[0].strip() or r[0]!=r[0].strip() for r in rows):
            return {'suspender':lado+' com colunas ou chave inválidas'}
        dup=sorted(k for k,n in Counter(r[0] for r in rows).items() if n>1)
        if dup:
            return {'suspender':lado+' com chave duplicada','chaves':dup}
    x,y=dict(a),dict(b)
    if x.keys()!=y.keys():
        return {'suspender':'chaves diferentes','faltam':sorted(x.keys()-y.keys()),'sobram':sorted(y.keys()-x.keys())}
    def formato(v): return bool(re.fullmatch('[A-Z0-9]{12}[0-9]{2}',v))
    if not all(map(formato,x.values())):
        return {'suspender':'formato de origem'}
    dif=[dict(chave=k,antes=x[k],depois=y[k],formato_retorno=formato(y[k])) for k in sorted(x) if x[k]!=y[k]]
    return {'preservado':not dif,'divergencias':dif}

def ler(p):
    with open(p,encoding='utf-8-sig',newline='') as f:
        it=csv.reader(f,strict=True)
        if next(it,None)!=['chave','cnpj']: raise ValueError('Cabeçalho esperado: chave,cnpj')
        return list(it)

if __name__=='__main__':
    if len(sys.argv)==3:
        r=comparar(ler(sys.argv[1]),ler(sys.argv[2]))
        print(json.dumps(r,ensure_ascii=False,indent=2))
        sys.exit(0 if r.get('preservado') else 2)
    if len(sys.argv)!=1: sys.exit('Use dois arquivos ou nenhum para o autoteste')
    t=json.loads(Path(__file__).with_name('resultados.json').read_text())
    a,s,n=[list(t[k]['exportacao'].items()) for k in ('texto','troca','so_numeros')]
    lote=[(str(i),a[0][1]) for i in range(21)]
    casos={'ordem':(a,a[::-1]),'troca':(a,s),'perda':(a,n),'duplicada_origem':(a+a[:1],a),'duplicada_retorno':(a,a+a[:1]),'substituida':(a,a[1:]+[('D',a[0][1])]),'vazia':(a,[('',a[0][1])]+a[1:]),'limite':(lote[:20],lote[:20]),'excesso':(lote,lote)}
    r={k:comparar(*v) for k,v in casos.items()}
    assert r['ordem']['preservado'] and r['limite']['preservado']
    for k in ('troca','perda'):
        assert [d['chave'] for d in r[k]['divergencias']]==['A','B']
        assert all(d['formato_retorno']==(k=='troca') for d in r[k]['divergencias'])
    assert all('suspender' in r[k] for k in list(casos)[3:7]+['excesso'])
    assert r['substituida']['faltam']==['A'] and r['substituida']['sobram']==['D']
    print(json.dumps(r,ensure_ascii=False,indent=2))
