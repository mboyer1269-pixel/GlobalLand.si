def compare(previous, proposed, approved_clear=()):
    def index(rows):
        result={}
        for row in rows:
            key=row.get('Handle')
            if not isinstance(key,str) or not key.strip() or key in result:
                raise ValueError('Missing or duplicate product handle')
            result[key]=row
        return result
    old,new=index(previous),index(proposed)
    findings=[]
    for key,row in new.items():
        if key not in old or 'Vendor' not in row:
            continue
        if 'Vendor' not in old[key]:
            findings.append([key,'baseline_vendor_unknown'])
            continue
        before,after=old[key]['Vendor'],row['Vendor']
        if not isinstance(before,str) or not isinstance(after,str):
            raise ValueError('Vendor must be text')
        if before.strip() and not after.strip():
            findings.append([key,'approved_clear' if key in approved_clear else 'confirm_before_overwrite'])
        elif before!=after:
            findings.append([key,'review_vendor_change'])
    return findings
