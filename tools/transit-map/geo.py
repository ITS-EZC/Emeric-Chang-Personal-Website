import json, math
LAT0, LON0 = 40.7580, -73.9855
KX = math.cos(math.radians(LAT0))*111320; KY = 110540
TH = math.radians(29.0); S, C = math.sin(TH), math.cos(TH)
UNIT = 10.0  # metres per SVG unit
def proj(lat, lon):
    x = (lon-LON0)*KX; y = (lat-LAT0)*KY
    u = x*S + y*C          # uptown
    v = x*C - y*S          # crosstown east
    return (-u/UNIT, -v/UNIT)   # screen: uptown left, east up

# clip window in screen units
X0, X1, Y0, Y1 = -1900, 1700, -1100, 900
def clip(poly):
    def inside(p, e):
        x, y = p
        return [x >= X0, x <= X1, y >= Y0, y <= Y1][e]
    def inter(a, b, e):
        (x1, y1), (x2, y2) = a, b
        if e < 2:
            X = X0 if e == 0 else X1; t = (X-x1)/(x2-x1); return (X, y1+t*(y2-y1))
        Y = Y0 if e == 2 else Y1; t = (Y-y1)/(y2-y1); return (x1+t*(x2-x1), Y)
    out = poly
    for e in range(4):
        inp, out = out, []
        if not inp: break
        s = inp[-1]
        for p in inp:
            if inside(p, e):
                if not inside(s, e): out.append(inter(s, p, e))
                out.append(p)
            elif inside(s, e): out.append(inter(s, p, e))
            s = p
    return out
def dp(pts, tol):
    if len(pts) < 3: return pts
    (x1, y1), (x2, y2) = pts[0], pts[-1]
    dx, dy = x2-x1, y2-y1; L = math.hypot(dx, dy) or 1e-9
    i, dm = 0, -1
    for k in range(1, len(pts)-1):
        x, y = pts[k]; d = abs(dy*x - dx*y + x2*y1 - y2*x1)/L
        if d > dm: i, dm = k, d
    if dm > tol: return dp(pts[:i+1], tol)[:-1] + dp(pts[i:], tol)
    return [pts[0], pts[-1]]
def area(p):
    return 0.5*abs(sum(p[i][0]*p[i-1][1]-p[i-1][0]*p[i][1] for i in range(len(p))))
def rings(geom):
    polys = geom['coordinates'] if geom['type'] == 'MultiPolygon' else [geom['coordinates']]
    for poly in polys:
        for ring in poly:
            yield [proj(la, lo) for lo, la in ring]
def topath(geom, tol=0.6, minarea=40):
    out = []
    for r in rings(geom):
        c = clip(r)
        if len(c) < 3: continue
        j = max(range(len(c)), key=lambda k: (c[k][0]-c[0][0])**2+(c[k][1]-c[0][1])**2)
        c = dp(c[:j+1], tol)[:-1] + dp(c[j:] + [c[0]], tol)[:-1]
        if len(c) < 3 or area(c) < minarea: continue
        out.append('M' + 'L'.join('%.1f %.1f' % p for p in c) + 'Z')
    return ''.join(out)

boro = json.load(open('boro.json'))
nj = json.load(open('nj.json'))
data = {}
for f in boro['features']:
    data[f['properties']['boroname']] = topath(f['geometry'])
data['NJ'] = ''.join(topath(f['geometry']) for f in nj['features'])
json.dump(data, open('land.json', 'w'))
for k, v in data.items(): print(k, len(v))
