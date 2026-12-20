from pathlib import Path
import hashlib,json,html,re
p=Path('products/services/print-fit-dec20/');p.mkdir(parents=True,exist_ok=True)
src=Path('products/research/dispatch-dec20/4533090.html').read_bytes()
assert hashlib.sha256(src).hexdigest()=='4422949270a0197e1dc9c6b86adec35bc376e77f575c887c23428e6b88707d7e'
# Millimetres. X length, Y depth, Z height. Illustrative solids only.
parts={'A':(0,80,0,200,0,150),'B':(80,300,0,200,0,150),'C':(55,245,0,200,150,350)}
dims={k:[b-a for a,b in zip(v[::2],v[1::2])] for k,v in parts.items()}
# A projects toward B. B projects up into C. C has sockets only.
allow={'A':[8,0,0],'B':[0,0,8],'C':[0,0,0]}
fit={k:[250-n-a-10 for n,a in zip(v,allow[k])] for k,v in dims.items()}
assert min(map(min,fit.values()))>=0
assert [max(v[i+1] for v in parts.values())-min(v[i] for v in parts.values()) for i in [0,2,4]]==[300,200,350]
assert parts['B'][1]-parts['B'][0]==220 and parts['C'][1]-parts['C'][0]==190
assert 150-50-80==20 and 55<225-6<225+6<245
out={'source':'https://www.peopleperhour.com/freelance-jobs/design/3d-design/3d-sculptor-custom-rock-water-feature-for-fdm-3d-printing-s-4533090','status_at_capture':'Open for Proposals','advertised_GBP':150,'units':'mm','envelopes_xxyyzz':parts,'nominal_xyz':dims,'projections_xyz':allow,'remaining_xyz_after_10mm_total_reserve':fit,'full_width_upper_excess_with_reserve_mm':300+10-250,'example_basin_edge_to_seam_mm':20,'example_tunnel_edge_to_upper_right_boundary_mm':14}
(p/'fit.json').write_text(json.dumps(out,indent=2))
svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 500"><rect width="760" height="500" fill="#fcfaf5"/><g font-family="sans-serif" fill="#142e40" font-size="15"><text x="30" y="32" font-size="22">Three print envelopes · concept only · mm</text>']
for k,v in parts.items():
 x,X,y,Y,z,Z=v
 svg.append(f'<rect x="{30+x}" y="{420-Z}" width="{X-x}" height="{Z-z}" fill="{dict(A="#fac788",B="#9adad2",C="#b3c9ee")[k]}" stroke="#142e40"/><text x="{42+x}" y="{446-Z}">{k}</text>')
svg+=['<path d="M255 390V120Q255 100 235 100H190Q175 100 175 115V151" stroke="#215bb0" fill="none" stroke-width="12"/><text x="30" y="445">Front · upper section must narrow to fit</text><text x="405" y="85">Base plan · hypothetical clearances</text><rect x="405" y="105" width="300" height="200" fill="#9adad2" stroke="#142e40"/><rect x="405" y="105" width="80" height="200" fill="#fac788" stroke="#142e40"/><circle cx="555" cy="205" r="50" fill="#fcfaf5" stroke="#142e40"/><circle cx="630" cy="205" r="6" fill="#215bb0"/><text x="517" y="210">Ø100 trial</text><text x="405" y="333">Split at 80 · basin centre at 150</text><text x="405" y="357">Blue shows a possible Ø12 route at x=225.</text><text x="405" y="381">The tube crosses the upper joint.</text><text x="30" y="480">Autonomous AI study · no printable geometry or water test</text></g></svg>']
(p/'layout.svg').write_text(''.join(svg))
print(out)