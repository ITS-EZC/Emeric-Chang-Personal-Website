import json, math
exec(open('routes.py').read().split("if __name__")[0])
r1 = lambda p: [round(p[0],1), round(p[1],1)]
HUB = P(40.8077,-73.9641)
BWY = [(40.8040,-73.9668),(40.7994,-73.9684),(40.7939,-73.9723),(40.7888,-73.9762),(40.7839,-73.9799),(40.7785,-73.9820),(40.7734,-73.9821),(40.7682,-73.9819),(40.7616,-73.9838),(40.7559,-73.9867),(40.7496,-73.9880),(40.7457,-73.9886),(40.7413,-73.9893),(40.7357,-73.9906),(40.7305,-73.9925),(40.7243,-73.9977),(40.7195,-74.0018)]
STN = {}
def st(id, p, dir='n', kind='stop'): STN[id] = {'x':r1(p)[0],'y':r1(p)[1],'dir':dir,'kind':kind}
st('columbia', HUB, 's', 'hub')
st('lawreview', P(40.7939,-73.9723))
st('prelaw', P(40.7839,-73.9799))
st('usao', P(40.7142,-74.0060))
st('contact', P(40.7131,-74.0041), 'n', 'term')
st('lawschool', P(40.6925,-73.9903), 'e', 'future')
st('policyinst', g(103,'8'))
st('senate', g(81,'8'))
st('nanda', ((g(42.7,'6')[0]+g(41.3,'6')[0])/2, g(42,'6')[1]), 'n', 'xfer')
st('polity', ((g(42.7,'Park')[0]+g(41.3,'Park')[0])/2, g(42,'Park')[1]), 'n', 'xfer')
STN['columbia']['ends']=[r1(g(116,'9')), r1(HUB)]
STN['nanda']['ends']=[r1(g(42.7,'6')), r1(g(41.3,'6'))]
STN['polity']['ends']=[r1(g(42.7,'Park')), r1(g(41.3,'Park'))]
st('secret', P(40.7158,-73.9970), 'e', 'secret')
st('alignment', g(96,'10'), 's')
st('skills', g(14,'Park'))
SUN = P(40.7908,-73.9809)
st('sundial', SUN, 's')
st('briefs', g(57,'12'), 's')
st('essays', g(23,'12'), 's')
st('fiction', P(40.7330,-74.0105), 's')
NM, BS, LW, CH = P(40.7925,-73.9575), P(40.7757,-73.9750), P(40.7755,-73.9665), P(40.7683,-73.9760)
st('archery', NM); st('music', BS); st('lit', LW, 's'); st('chess', CH)
L = {}
L['law'] = [HUB] + [P(*a) for a in BWY] + [P(40.7142,-74.0060), P(40.7131,-74.0041)]
L['lawext'] = [P(40.7131,-74.0041), P(40.7110,-74.0012), P(40.7036,-73.9932), P(40.6990,-73.9905), P(40.6925,-73.9903)]
L['policy'] = [g(116,'9'), g(110,'9'), g(110,'8'), g(42.7,'8'), g(42.7,'Park')]
L['tech'] = [g(116,'10'), g(41.3,'10'), g(41.3,'Park'), g(14,'Park'), P(40.7301,-73.9911), P(40.7259,-73.9947), P(40.7223,-73.9971), P(40.7188,-74.0002), P(40.7131,-74.0041)]
RIV = [P(40.8090,-73.9672), P(40.7956,-73.9765), SUN, P(40.7807,-73.9872)]
L['writing'] = [HUB] + RIV + [g(57,'12'), g(42,'12'), g(23,'12'), P(40.7420,-74.0092), P(40.7330,-74.0105)]
L['shuttle'] = [g(116,'9'), g(116,'6'), g(110,'6'), NM, P(40.7840,-73.9640), LW, P(40.7790,-73.9690), BS, P(40.7720,-73.9765), CH]
lines = {k:[r1(p) for p in v] for k,v in L.items()}
# grid
grid = []
for s_ in range(14, 156):
    a, b = g(s_, '12'), g(s_, 'York' if s_ < 96 else '1')
    grid.append([r1(a), r1(b), 1 if s_ in (14,23,34,42,57,72,86,96,110,125,145) else 0])
for av in AVE:
    grid.append([r1(g(14,av)), r1(g(155 if av in ('5','6','7','8','10','12','Mad','Park','Lex','3','2','1') else 96, av)), 1 if av in ('5','8','Park') else 0])
park = [r1(g(59,'5')), r1(g(59,'8')), r1(g(110,'8')), r1(g(110,'5'))]
bway = [r1(p) for p in [HUB] + [P(*a) for a in BWY] + [P(40.7142,-74.0060), P(40.7090,-74.0105), P(40.7056,-74.0134)]]
AVE['6.5']=1.57
labels = [
 ['Harlem', P(40.8116,-73.9465), 'hood'], ['Upper West Side', g(84,'11.5') if False else P(40.7850,-73.9790), 'hood'],
 ['Upper East Side', P(40.7736,-73.9566), 'hood'], ['Midtown', P(40.7590,-73.9790), 'hood'], ['Chelsea', P(40.7465,-74.0014), 'hood'],
 ['Greenwich Village', P(40.7300,-74.0000), 'hood'], ['East Village', P(40.7265,-73.9815), 'hood'], ['SoHo', P(40.7233,-74.0030), 'hood'],
 ['Financial District', P(40.7075,-74.0100), 'hood'], ['Lower East Side', P(40.7150,-73.9860), 'hood'], ['Morningside Heights', P(40.8100,-73.9600), 'hood'],
 ['Hell’s Kitchen', P(40.7638,-73.9918), 'hood'], ['Murray Hill', P(40.7479,-73.9757), 'hood'],
 ['BROOKLYN', P(40.6930,-73.9650), 'boro'], ['QUEENS', P(40.7470,-73.9250), 'boro'], ['THE BRONX', P(40.8150,-73.9050), 'boro'], ['NEW JERSEY', P(40.7550,-74.0450), 'boro'],
 ['Hudson River', P(40.7700,-74.0050), 'water'], ['East River', P(40.7520,-73.9610), 'water'], ['Harlem River', P(40.8080,-73.9330), 'water'], ['Upper New York Bay', P(40.6950,-74.0280), 'water'],
 ['Central Park', g(84,'6.5'), 'park']]
AVE['6.5']=1.57
labels[-1][1] = g(85,'6.5')
labels = [[t, r1(p), k] for t,p,k in labels]
land = json.load(open('land.json'))
north = proj(LAT0+0.01, LON0); o = proj(LAT0, LON0)
ang = math.degrees(math.atan2(north[1]-o[1], north[0]-o[0]))
json.dump({'land':land,'stations':STN,'lines':lines,'grid':grid,'park':park,'bway':bway,'labels':labels,'north':round(ang,1)}, open('mapdata.json','w'), separators=(',',':'))
print('north angle', ang)
print({k:v for k,v in STN.items() if k in ('columbia','contact','lawschool')})
import os; print(os.path.getsize('mapdata.json'))

# assemble the page: inline the map data into the template
import os
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, 'transit.src.html')).read()
content = open(os.path.join(here, 'content.js')).read()
open(os.path.join(here, '..', '..', 'transit.html'), 'w').write(src.replace('/*MAPDATA*/', open('mapdata.json').read()).replace('/*CONTENT*/', content))
print('wrote transit.html')
