import math
W,H=900,380
cx,cy,rx,ry,n=545,318,225,46,11
items=[]
for i in range(n):
    a=i/n*2*math.pi+0.2
    items.append(dict(x=cx+rx*math.cos(a),y=cy+ry*math.sin(a),d=(math.sin(a)+1)/2,a=a,k=i))
items.sort(key=lambda b:b['y'])
g=[]
# horizon and sky glow
g.append('<defs><linearGradient id="ssk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9fb3cf" stop-opacity="0"/><stop offset="1" stop-color="#9fb3cf" stop-opacity=".22"/></linearGradient><linearGradient id="ssh" x1="0" x2="1"><stop offset="0" stop-color="#dbe4ef" stop-opacity="0"/><stop offset=".35" stop-color="#dbe4ef" stop-opacity=".55"/><stop offset="1" stop-color="#dbe4ef" stop-opacity=".55"/></linearGradient><linearGradient id="ssb" x1="0" x2="1"><stop offset="0" stop-color="#14274a"/><stop offset=".5" stop-color="#1d3660"/><stop offset="1" stop-color="#14274a"/></linearGradient></defs>')
g.append(f'<line x1="0" y1="200" x2="{W}" y2="200" stroke="url(#ssh)" stroke-width="1.2"/>')
# sand mound
g.append(f'<path d="M150 {H} C260 318 400 292 560 290 C700 289 820 300 {W} 316 L{W} {H} Z" fill="#ece0c9"/>')
g.append(f'<path d="M150 {H} C260 318 400 292 560 290 C700 289 820 300 {W} 316" fill="none" stroke="#c9a46c" stroke-width="1.2" opacity=".7"/>')
for b in items:
    sc=0.62+0.38*b['d']; k=b['k']
    h=190*sc*(0.9+0.2*((k*53)%10)/10); w=40*sc*(0.88+0.24*((k*37)%10)/10); hw=w/2
    lean=-math.cos(b['a'])*4+((k*13)%7-3)*0.7
    x,y=b['x'],b['y']
    g.append(f'<ellipse cx="{x:.1f}" cy="{y+1:.1f}" rx="{w*0.85:.1f}" ry="{2+3*sc:.1f}" fill="#264f86" opacity=".22"/>')
    p=(f'M{-hw:.1f} 0 L{-hw*0.97:.1f} {-h*0.6:.1f} C{-hw*0.93:.1f} {-h*0.88:.1f} {-hw*0.42:.1f} {-h:.1f} 0 {-h:.1f} '
       f'C{hw*0.42:.1f} {-h:.1f} {hw*0.93:.1f} {-h*0.88:.1f} {hw*0.97:.1f} {-h*0.6:.1f} L{hw:.1f} 0 Z')
    g.append(f'<g transform="translate({x:.1f} {y:.1f}) rotate({lean:.2f})"><path d="{p}" fill="url(#ssb)" stroke="#c9a46c" stroke-width="{1.3*sc:.2f}" stroke-linejoin="round"/><line x1="0" y1="{-h*0.985:.1f}" x2="0" y2="-2" stroke="#c9a46c" stroke-width="{0.9*sc:.2f}" opacity=".65"/></g>')
svg=f'<svg class="ss-circle" viewBox="0 0 {W} {H}" preserveAspectRatio="xMaxYMax meet" aria-hidden="true">'+''.join(g)+'</svg>'
open('/tmp/ss/circle.svg','w').write(svg)
print(len(svg))
