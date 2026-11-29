import json
import sys
from decimal import Decimal, InvalidOperation, ROUND_FLOOR, localcontext

STAGES = ('intake', 'execution', 'manual_sku_comparison', 'report_preparation', 'revision', 'administration')
PRICE_CAD = Decimal('60')


def number(item):
    try:
        value = Decimal(str(item))
    except InvalidOperation:
        return None
    return value if value.is_finite() and value >= 0 else None


def evaluate(payload):
    target = number(payload.get('hourly_target_cad'))
    percent = number(payload.get('fee_percent'))
    fixed = number(payload.get('fixed_fee_cad'))
    fee_basis = payload.get('fee_basis')
    missing = []
    if target is None or target == 0:
        missing.append('positive hourly_target_cad')
    if percent is None or percent > 100:
        missing.append('fee_percent in 0..100')
    if fixed is None:
        missing.append('nonnegative fixed_fee_cad')
    if fee_basis not in ('verified', 'hypothetical'):
        missing.append('fee_basis')
    stages = payload.get('stages') or {}
    minutes = {}
    basis = {}
    for name in STAGES:
        stage = stages.get(name) or {}
        minutes[name] = number(stage.get('minutes'))
        basis[name] = stage.get('basis')
        if minutes[name] is None or basis[name] not in ('observed', 'hypothetical'):
            missing.append(name)
    if missing:
        return {'decision': 'DEFER_INSUFFICIENT_EVIDENCE', 'missing_or_invalid': missing, 'stage_basis': basis}
    with localcontext() as context:
        context.prec = 40
        remaining = PRICE_CAD - PRICE_CAD * percent / 100 - fixed
        total = sum(minutes.values())
        maximum = max(Decimal(0), remaining) * 60 / target
        fits = remaining >= 0 and total * target <= remaining * 60
        displayed_maximum = maximum.quantize(Decimal('0.01'), rounding=ROUND_FLOOR).normalize()
    return {
        'decision': 'QUOTE_SUBJECT_TO_OPERATOR_APPROVAL' if fits else 'NARROW_SCOPE',
        'provisional_gross_cad': str(PRICE_CAD),
        'maximum_total_minutes': format(displayed_maximum, 'f'),
        'entered_total_minutes': str(total),
        'fee_basis': fee_basis,
        'stage_basis': basis,
    }


if __name__ == '__main__':
    print(json.dumps(evaluate(json.load(sys.stdin))))
