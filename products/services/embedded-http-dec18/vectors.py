import io,json,hashlib
from pathlib import Path
root=Path(__file__).parent
cr=b'\r\n'
payload='AéB'.encode()
def read(parts):
    buf=bytearray()
    stream=iter(parts)
    def take(n):
        while len(buf)<n:
            try: buf.extend(next(stream))
            except StopIteration: raise EOFError
        v=bytes(buf[:n])
        del buf[:n]
        return v
    def line():
        v=bytearray()
        while not v.endswith(cr): v.extend(take(1))
        return bytes(v[:-2])
    def fields():
        d={}
        while (v:=line()):
            k,val=v.split(b': ',1)
            d[k]=val
        return d
    start=line()
    h=fields()
    if b'Content-Length' in h:
        return start,take(int(h[b'Content-Length'])),{}
    assert h[b'Transfer-Encoding']==b'chunked'
    body=b''
    while (n:=int(line(),16)):
        body+=take(n)
        assert take(2)==cr
    return start,body,fields()
cases=[]
for start in [b'POST /batch HTTP/1.1',b'HTTP/1.1 200 OK']:
    for chunk in [False,True]:
        head=start+cr+(b'Host: example.invalid\r\n' if start.startswith(b'POST') else b'')
        if chunk:
            head+=b'Transfer-Encoding: chunked\r\nTrailer: X-Batch\r\n\r\n'
            wire=head+b'2\r\nA\xc3\r\n2\r\n\xa9B\r\n0\r\nX-Batch: seven\r\n\r\n'
        else:
            head+=b'Content-Length: 4\r\n\r\n'
            wire=head+payload
        expected=(start,payload,{b'X-Batch':b'seven'} if chunk else {})
        for i in range(len(wire)+1):
            assert read([wire[:i],wire[i:]])==expected
            if i<len(wire):
                try: read([wire[:i]])
                except EOFError: pass
                else: raise AssertionError(i)
        assert read([bytes([b]) for b in wire])==expected
        cases.append(dict(start=start.decode(),chunked=chunk,wire_hex=wire.hex(),wire_bytes=len(wire),body_start=len(head),decoded_hex=payload.hex(),trailer_field_range_zero_based_half_open=[wire.index(b'X-Batch: seven'),len(wire)-2] if chunk else None,split_checks=len(wire)+1,incomplete_checks=len(wire),one_byte_reads=True))
out=root/'vectors.json'
out.write_text(json.dumps(cases,indent=2)+'\n')
print(len(cases),sum(c['split_checks'] for c in cases),sum(c['incomplete_checks'] for c in cases),hashlib.sha256(out.read_bytes()).hexdigest())