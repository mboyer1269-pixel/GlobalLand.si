from pathlib import Path
from collections import Counter
truth='N'*95+'P'*5
def score(pred):
    if len(pred)!=len(truth) or set(pred)-set('NP?'): raise ValueError('invalid predictions')
    c=Counter(zip(truth,pred))
    tp,fp,fn,tn,ap,an=[c[tuple(k)] for k in ('PP','NP','PN','NN','P?','N?')]
    covered=len(pred)-ap-an
    pct=lambda a,b:f'{100*a/b:.1f}%' if b else 'undefined'
    decision='PASS' if tp>=4 and fp<=1 and ap+an<=2 else 'HOLD'
    return [tp,fp,fn,tn,ap,an,pct(covered,len(pred)),pct(tp+tn,covered),pct(tp,tp+fp),pct(tp,tp+fn+ap),decision]
rows={'Always N':'N'*100,'Defer every P':'N'*95+'?'*5,'Balanced':'N'*94+'P'+'P'*4+'?','False alarms':'N'*93+'PP'+'P'*5}
results={k:score(v) for k,v in rows.items()}
assert results['Always N'][7:]==['95.0%','undefined','0.0%','HOLD']
assert results['Defer every P'][6:]==['95.0%','100.0%','undefined','0.0%','HOLD']
assert results['Balanced']==[4,1,0,94,1,0,'99.0%','99.0%','80.0%','80.0%','PASS']
assert results['False alarms'][-1]=='HOLD' and score('?'*100)[7]=='undefined'
print('| Policy | TP | FP | FN | TN | Deferred P | Deferred N | Coverage | Accuracy on decided rows | Precision | Recall incl. deferred | Gate |')
print('|'+'---|'*12)
for k,v in results.items(): print('| '+' | '.join(map(str,[k]+v))+' |')
