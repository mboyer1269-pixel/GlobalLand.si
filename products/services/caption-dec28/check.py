import re
def check(srt,script,duration_ms):
    errors=[]
    prior=0
    words=[]
    def ms(s):
        if not re.fullmatch(r'\d{2}:[0-5]\d:[0-5]\d,\d{3}',s): raise ValueError('timestamp')
        h,m,t,n=map(int,re.split('[:,]',s))
        return ((h*60+m)*60+t)*1000+n
    for i,block in enumerate(re.split(r'\n[ \t]*\n',srt.replace('\r\n','\n').strip()),1):
        a,b,*lines=block.splitlines()
        if a!=str(i): errors.append([i,'numbering'])
        start,end=map(ms,b.split(' --> '))
        if start<prior: errors.append([i,'overlap or out of order'])
        if end<=start: errors.append([i,'nonpositive duration'])
        if end>duration_ms: errors.append([i,'past end'])
        if not ' '.join(lines).strip(): errors.append([i,'empty'])
        prior=end
        words.extend(' '.join(lines).split())
    if words!=script.split(): errors.append([0,'script mismatch'])
    return errors
if __name__=='__main__':
    import sys,json,pathlib
    a,b,c=sys.argv[1:]
    result=check(pathlib.Path(a).read_text(encoding='utf-8-sig'),pathlib.Path(b).read_text(encoding='utf-8'),int(c))
    print(json.dumps(result))
    sys.exit(2 if result else 0)
