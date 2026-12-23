from decimal import Decimal as D
from pathlib import Path
import json, hashlib
p=Path(__file__).parent
raw=(p/'usdcad.json').read_bytes()
assert hashlib.sha256(raw).hexdigest()=='39a52d05a814c737bea248f47c09d437533eeb265e90a28eeab6c0ae56ef41b8'
rate=next(D(x['FXUSDCAD']['v']) for x in json.loads(raw)['observations'] if x['d']=='2026-12-22')
def check(mult,gross,fee,net):
    if mult is None: return 'hold: conversion rate missing'
    converted=10000*D(mult)
    if converted!=converted.to_integral_value():return 'hold: need rounding policy'
    return dict(conversion_gap=gross-int(converted),net_gap=net-(gross-fee),reference_difference=gross-int(10000*rate))
a=check('1.4200',14200,300,13900)
b=check('1.4200',14347,447,13900)
c=check('1.4200',14200,300,14000)
assert a==dict(conversion_gap=0,net_gap=0,reference_difference=-147)
assert b==dict(conversion_gap=147,net_gap=0,reference_difference=0)
assert c['net_gap']==100 and check(None,0,0,0).startswith('hold') and check('1.42001',0,0,0).startswith('hold')
print(json.dumps(dict(unit='CAD cents',consistent=a,offsetting=b,wrong_net=c),indent=2))
