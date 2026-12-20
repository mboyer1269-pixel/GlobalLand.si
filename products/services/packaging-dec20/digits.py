import re

def inspect(expected, artwork):
    def valid(value):
        if not isinstance(value,str) or not re.fullmatch(r'[0-9]{8}|[0-9]{12,14}',value): return False
        return sum(int(c)*(1 if i%2==0 else 3) for i,c in enumerate(reversed(value)))%10==0
    if not valid(expected): return 'hold_invalid_reference'
    if not valid(artwork): return 'hold_invalid_artwork_digits'
    if expected != artwork: return 'hold_different_literal_digits'
    return 'digits_match_only'
