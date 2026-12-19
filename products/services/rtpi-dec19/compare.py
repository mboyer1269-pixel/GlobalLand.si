from collections import Counter
def compare(expected,actual):
    a,b=map(Counter,(expected,actual))
    return dict(missing=list((a-b).elements()),unexpected=list((b-a).elements()))
if __name__=='__main__':
    base=[('weekday','T1',1,'007','23:57'),('weekday','T1',2,'7','24:05'),('weekday','T1',3,'007','24:16')]
    assert compare(base,base[::-1])==dict(missing=[],unexpected=[])
    for i,change in [(1,('weekday','T1',2,'7','00:05')),(0,('weekday','T1',1,'7','23:57')),(2,base[1])]:
        received=base.copy()
        received[i]=change
        result=compare(base,received)
        assert result==dict(missing=[base[i]],unexpected=[change])
        print(result)
