"""Offline comparison. One fixed:auction pair per month."""
import sys
def costs(f,a):
    if min(f,a)<0: raise ValueError('Use nonnegative listing counts')
    return [30*(f+a),2700+10*max(0,f-250)+15*max(0,a-100),7700+5*max(0,f-1500)+15*max(0,a-600),43700+15*max(0,a-1000)]
if __name__=='__main__':
    if len(sys.argv)<2: raise SystemExit('Enter one fixed:auction count pair per month')
    rows=[costs(*map(int,s.split(':'))) for s in sys.argv[1:]]
    totals=list(map(sum,zip(*rows)))
    print(' | '.join(f'{name} £{n//100}.{n%100:02d}'+(' (lowest)' if n==min(totals) else '') for name,n in zip(['No Shop','Basic','Featured','Anchor'],totals)))
