"""Vergelijkt de schacht met de laserhoogtemeting (AHN): buitenste laserpunten per hoogte horen op de straal van het model te liggen."""
import os,sys,numpy as np; R=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,R+'/lokaal'); from lok import *
i,j=np.where(D-4.75>1); X=a+(j+.5)/2-O[0]; Y=h-(i+.5)/2-O[1]; z=D[i,j]-4.75; r=np.hypot(X,Y); m=r<4
print('as uit punten boven 25 m: x %.2f y %.2f m'%tuple(np.mean(c[m&(z>25)]) for c in(X,Y))); print('hoogste laserpunt %.2f m, model 70.70 m (bovenring)'%z[m].max())
for z0,z1 in((3.5,20),(20,40),(40,55),(56,70)): k=m&(z>z0)&(z<=z1); zm=(z0+z1)/2; print('z %4.1f-%4.1f: grootste straal laser %.2f m (raster 0,5 m), model op %.0f m %.2f m, n=%d'%(z0,z1,r[k].max() if k.any() else 0,z0,2.68-1.03*(z0-3.15)/52.55 if z0<55 else 1.6,k.sum()))
