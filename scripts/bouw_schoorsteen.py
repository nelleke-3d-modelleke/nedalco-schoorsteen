"""Schoorsteen van de voormalige Zuid-Nederlandsche Spiritusfabriek / Nedalco (1938, Canoy-Herfkens; staalkroon 2011), Spirituslaan, Bergen op Zoom - FreeCAD-model.
Draaien: scripts/bouw.sh. Document in mm; hieronder maten in meters. x = oost, y = noord, z = 0 = maaiveld = NAP + 4,75 m. [L] laserhoogte AHN, [F] foto's, [B] BOEi, [A] aangenomen."""
import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); NAAM='Nedalco_Schoorsteen'
for f_ in('gereedschap','bekleding'): exec(compile(open(ROOT+'/scripts/%s.py'%f_).read(),f_+'.py','exec'))
G1='1 Gemetselde schacht'; G2='2 Trekbanden'; G3='3 Staalkroon (2011)'; G4='4 Ladder, antennes en verlichting'; G5='5 Maaiveld'
ZS,ZT,ZV=55.7,70.7,3.0; RV,RO,RT=2.81,2.68,1.65            # top metselwerk [L], top staal [L], voet [F]; stralen voet [B 5,62 m], schachtvoet, schachttop [F]
R=lambda z:RV if z<ZV else RO+(RT-RO)*(z-ZV-.15)/(ZS-ZV-.15) if z>ZV+.15 else RV+(RO-RV)*(z-ZV)/.15
def om(hoek,r,z=0): return App.Placement(V(r*1000*math.sin(math.radians(hoek)),r*1000*math.cos(math.radians(hoek)),z*1000),App.Rotation(V(0,0,1),180-hoek)).toMatrix()      # kompashoek; -Y wijst naar buiten
# ================================================================ schacht
DH=68.                                            # deuropening op maaiveld [bron bijlage cultuurhistorie]; richting (naar het pad) [A]
deur=_tr(pp(bp(450,2150,True,430),-500,1700),om(DH,RV)); kern=draai([(RV*1000-8,0),(RV*1000-8,ZV*1000),(RO*1000-8,ZV*1000+150),(RT*1000-8,ZS*1000)]).cut(draai([(1300,-10),(1300,3000),(1390,ZS*1000+10)])); zet('Schacht - kern (radiaalsteen, hol 2,6 m)',kern.cut(deur),G1,'bakvoeg')
u=[[],[],[]]; LG=93.; j=0; dg=bp(450+230,2150+230,True,500)
while j*LG<ZS*1000-1:
    a,b=j*LG+4,(j+1)*LG-4; ra,rb=R(a/1000)*1000,R(b/1000)*1000; n=round(2*math.pi*ra/168); t=(np.arange(n)+.5*(j%2))*2*math.pi/n; d=2*math.pi/n-8/ra; c=rng.integers(0,3,n); e=rng.uniform(-1.5,1.5,n)
    if a<2500: tt=np.degrees(t+d/2)-DH; tt=(tt+180)%360-180; vr=~((abs(tt)<13.95)&(np.array([dg.contains(shapely.Point(math.radians(q)*ra,(a+b)/2)) for q in tt]))); t,c,e=t[vr],c[vr],e[vr]
    P=lambda th,r,z:np.stack([(r+e)*np.sin(th),(r+e)*np.cos(th),np.full(th.shape,z)],1)
    p,q,r_,s=P(t+d,ra,a),P(t,ra,a),P(t,rb,b),P(t+d,rb,b); T=np.stack([np.stack([p,q,r_],1),np.stack([p,r_,s],1)],1)
    for k in range(3): u[k].append(T[c==k].reshape(-1,3,3))
    j+=1
for k in range(3): mesh('Schacht - radiaalstenen %d'%(k+1),np.concatenate(u[k]),G1,'kerk%d'%k)
print('stenen',sum(len(x) for l in u for x in l)//2); MD=om(DH,RV)
ro=[]
for i in range(15): t0,t1=[math.pi*k/15 for k in(i,i+1)]; w=Polygon([(0,1650),(3e3*math.cos(t0),1650+3e3*math.sin(t0)),(3e3*math.cos(t1),1650+3e3*math.sin(t1))]); ro.append(pp(bp(670,2370,True,650).difference(bp(450,2150,True,430)).intersection(w).intersection(sbox(-900,1600,900,3e3)).buffer(-4),-45,200))
zet('Deur - rollaag en dagkanten',_tr(comp(ro+[pp(sbox(min(e*450,e*670),z+4,max(e*450,e*670),z+89),-45,200) for e in(-1,1) for z in np.arange(0,1600,93)]),MD),G1,'kerk1'); zet('Deur',_tr(comp([pp(bp(450,2150,True,430),140,190),box(-430,430,128,142,300,380),box(-430,430,128,142,1400,1480),box(300,360,110,142,950,1100)]),MD),G1,'deurgroen')
zet('Voetlijst - afdekking van de plint',draai([(RV*1000+6,2990),(RV*1000+10,3010),(RO*1000+12,3165),(RO*1000-60,3165),(RO*1000-60,2990)]).cut(Part.makeCylinder(RO*1000-50,400,V(0,0,2900))),G1,'hardsteen')
zet('Afdekrand metselwerk',Part.makeCylinder(RT*1000+45,90,V(0,0,ZS*1000-10)).cut(Part.makeCylinder(1390,200,V(0,0,ZS*1000-60))),G1,'staal')
# ================================================================ trekbanden: om de 1,35 m, sloten boven elkaar [F]
bd=[];sl=[]; z=3.35; n=0
while z<ZS-.6: r=R(z)*1000; bd.append(Part.makeCylinder(r+15,80,V(0,0,z*1000)).cut(Part.makeCylinder(r-4,90,V(0,0,z*1000-5)))); sl+=[om(h,R(z),z) for h in(205.,25.)]; z+=1.35; n+=1
zet('Trekbanden (%dx)'%n,comp(bd),G2,'band'); reeks('Spanslot trekband',comp([box(-150,-90,-75,5,-15,95),box(90,150,-75,5,-15,95),buis((-190,-45,40),(190,-45,40),14),box(-205,-180,-62,-28,22,58),box(180,205,-62,-28,22,58)]),sl,G2,'band'); print('banden',n)
# ================================================================ staalkroon: 12 staanders, 12 ringen, spaken en schoren [F]
NS=12; RB_,RK=1.52,1.24; z0,z1=ZS+.08,ZT-.75; rs=lambda z:(RB_+(RK-RB_)*(z-z0)/(z1-z0)); NR=11; st=[];ri=[];sp=[]
pt=lambda h,r,z:(r*1000*math.sin(math.radians(h)),r*1000*math.cos(math.radians(h)),z*1000)
for i in range(NS): h=i*360/NS; st.append(buis(pt(h,rs(z0),z0),pt(h,rs(z1+.6),z1+.6),45))
for k in range(NR+1):
    z=z0+(z1-z0)*k/NR; r=rs(z)*1000+45; ri.append(Part.makeCylinder(r+12,100,V(0,0,z*1000)).cut(Part.makeCylinder(r,120,V(0,0,z*1000-10))))
    sp+=[buis(pt(h,.09,z+.05),pt(h,rs(z),z+.05),24) for h in(0,60,120,180,240,300)]
    if k<NR: zz=z0+(z1-z0)*(k+1)/NR; sp+=[buis(pt(h+(180 if k%2 else 0),rs(z),z+.05),pt(h+(180 if k%2 else 0),.09,zz+.05),20) for h in(0,60,120,180,240,300)]
zet('Kroon - staanders (12x)',comp(st),G3,'staal'); zet('Kroon - ringen',comp(ri),G3,'staal'); zet('Kroon - spaken en schoren',comp(sp),G3,'staal'); zet('Kroon - middenbuis',Part.makeCylinder(90,(z1-z0+.4)*1000,V(0,0,z0*1000)),G3,'staal')
zet('Kroon - bovenring',Part.makeCylinder(1375,750,V(0,0,ZT*1000-750)).cut(Part.makeCylinder(1345,800,V(0,0,ZT*1000-770))).fuse(Part.makeCylinder(1375,30,V(0,0,ZT*1000-750)).cut(Part.makeCylinder(1215,60,V(0,0,ZT*1000-760)))),G3,'staal'); zet('Kroon - voetring',Part.makeCylinder(1600,40,V(0,0,ZS*1000+80)).cut(Part.makeCylinder(1400,60,V(0,0,ZS*1000+70))),G3,'staal')
ML=[om(i*30+15,1.05,ZS+.55) for i in range(12)]; reeks('LED-armatuur (12x)',comp([box(-45,45,-40,40,0,700),box(-60,60,-10,60,250,330),buis((0,30,290),(0,430,290),14)]),ML,G3,'zwart'); reeks('LED-armatuur - lens',box(-32,32,-50,-39,60,640),ML,G3,'led')
zet('Bliksemafleider',comp([buis(pt(100,1.36,ZT-.4),pt(100,1.36,ZT+1.1),10)]+[buis(pt(100,R(z)+.03,z),pt(100,R(min(z+4,ZS))+.03,min(z+4,ZS)),8) for z in np.arange(3.2,ZS,4)]),G4,'staal')
# ================================================================ ladder (onderste deel) en antennes [luchtfoto: hoogte en richting teruggerekend]
HL=95.; q=[]; za,zb=2.6,15.5
for e in(-1,1): a,b=[V(*pt(HL,R(z)+.22,z)) for z in(za,zb)]; t=V(math.cos(math.radians(HL)),-math.sin(math.radians(HL)),0)*(e*225); q.append(buis(tuple(a+t),tuple(b+t),22))
for z in np.arange(za+.2,zb,.3): c=V(*pt(HL,R(z)+.22,z)); t=V(math.cos(math.radians(HL)),-math.sin(math.radians(HL)),0)*225; q.append(buis(tuple(c-t),tuple(c+t),11))
for z in np.arange(4.6,zb,.9): k=Part.makeCylinder(385,45,V(*pt(HL,R(z)+.50,z))).cut(Part.makeCylinder(377,65,V(*pt(HL,R(z)+.50,z-.01)))); q.append(k.cut(_tr(box(-900,900,0,900,-100,200),om(HL,R(z)+.2,z))))
for a_ in(-60,-20,20,60): q.append(buis(*[tuple(V(*pt(HL,R(z)+.5,z))+V(*[v*381 for v in(math.sin(math.radians(HL+a_)),math.cos(math.radians(HL+a_)),0)])) for z in(4.6,15.2)],9))
for z in np.arange(3.0,zb,2.7): q+=[_tr(box(e*225-20,e*225+20,-230,10,-20,20),om(HL,R(z),z)) for e in(-1,1)]
zet('Klimladder met kooi',comp(q),G4,'staal')
an=[(147,31.4),(212,20.5),(95,23.7),(90,41.),(270,42.),(330,31.4)]; MA=[om(h,R(z),z) for h,z in an]; reeks('Antennepaneel',comp([box(-85,85,-330,-210,-1000,1000),box(-60,60,-335,-325,-960,960),box(-30,30,-215,10,-720,-660),box(-30,30,-215,10,660,720)]),MA,G4,'antenne'); reeks('Antennepaneel - kabelgoot',box(-30,30,-45,5,-3000,-900),MA,G4,'antenne')
zet('Schijnwerper',_tr(comp([box(-30,30,-420,10,-30,30),buis((0,-400,-200),(0,-400,350),25),Part.makeCone(120,170,240,V(0,-520,380),V(0,-1,.35))]),om(265,R(33),33)),G4,'antenne')
# ================================================================ maaiveld [luchtfoto]
px=lambda l:[(x/20-34.4,36.3-y/20) for x,y in l]
def rond(l):
    p=np.array(l,float)
    for _ in range(3): q=np.roll(p,-1,0); p=np.stack([.75*p+.25*q,.25*p+.75*q],1).reshape(-1,2)
    return [tuple(c) for c in p]
def vl(nm,P,z0,z1,kl): zet(nm,comp([Part.Face([Part.makePolygon([V(x*1000,y*1000,z0*1000) for x,y in q.coords]) for q in[g.exterior]+list(g.interiors)]).extrude(V(0,0,(z1-z0)*1000)) for g in getattr(P,'geoms',[P]) if g.area>.1]),G5,kl)
B=[[(645,775),(765,712),(850,705),(888,745),(882,805),(840,852),(740,866),(640,842),(530,800),(590,765)],[(872,655),(878,612),(960,602),(1120,560),(1250,500),(1390,425),(1398,520),(1200,630),(1080,700),(980,765),(925,745)],[(375,310),(560,300),(700,280),(835,258),(842,300),(800,410),(740,485),(620,495),(500,440),(420,380)],[(875,485),(888,380),(975,235),(1110,232),(1245,230),(1255,310),(1180,395),(1060,455),(930,495)],[(145,440),(170,400),(250,395),(380,455),(500,525),(565,580),(520,695),(480,745),(380,640),(230,560)]]
be=shapely.union_all([Polygon(rond(px(l))).buffer(0) for l in B]).difference(shapely.Point(0,0).buffer(RV+.75)); pad=Polygon(rond(px([(560,590),(700,575),(830,600),(880,610),(870,690),(930,760),(1010,775),(960,820),(890,870),(700,900),(520,850),(480,760),(540,680)]))).buffer(0)
vl('Grond',Polygon(px([(-400,-400),(1800,-400),(1800,1800),(-400,1800)])),-.4,-.06,'klinker'); vl('Halfverharding rond de voet',pad.difference(be),-.06,.0,'halfverharding'); vl('Beplantingsvakken',be,-.06,.05,'perk'); vl('Kantopsluiting',be.buffer(.09).difference(be),-.06,.07,'hardsteen'); vl('Betonrand om de voet',shapely.Point(0,0).buffer(RV+.7).difference(shapely.Point(0,0).buffer(RV-.02)),-.06,.06,'cement')
KA=[((605,672),3.6,3.0,2.95,38),((440,598),2.1,2.6,1.9,-28),((505,638),2.1,2.6,1.9,-28)]; q=[]
for (x,y),a,b,h,dr in KA: (cx,cy),=px([(x,y)]); s=comp([bx_ for bx_ in(box(-a*500,a*500,-b*500,b*500,0,h*1000-120),box(-a*500-60,a*500+60,-b*500-60,b*500+60,h*1000-120,h*1000),box(-450,450,-b*500-25,-b*500,80,h*1000-400),box(-a*500-12,-a*500,-300,300,h*600,h*800))]); q.append(_tr(s,App.Placement(V(cx*1000,cy*1000,-50),App.Rotation(V(0,0,1),dr)).toMatrix()))
zet('Techniekkasten',comp(q),G5,'kast')
ke=draai([(0,0),(230,30),(270,130),(200,260),(90,310),(0,320)]); reeks('Zwerfkei',ke,[schuif(x*1000,y*1000,-20)*App.Placement(V(),App.Rotation(V(0,0,1),x*77)).toMatrix() for x,y in px([(565,815),(632,846),(688,858),(735,866),(780,867),(825,860),(858,838),(808,620),(840,622),(840,270),(1235,345),(872,400)])],G5,'kei')
opslaan()
