# GoK average depth from GEBCO 2026 - Claude, 21 Nov 2026. Run beside gebco_2026_n22.5_s20.0_w71.0_e73.0.nc (needs numpy, netCDF4, scipy, matplotlib).
import numpy as np, netCDF4
from scipy import ndimage
from matplotlib.path import Path
ds=netCDF4.Dataset('gebco_2026_n22.5_s20.0_w71.0_e73.0.nc')
lat=ds['lat'][:]; lon=ds['lon'][:]; z=ds['elevation'][:].astype(float)
LON,LAT=np.meshgrid(lon,lat)
d=1/240
R=6371.0088
cell=(np.radians(d)*R)**2*np.cos(np.radians(LAT))  # km2
def side(p,q):  # >0 left of p->q
    return (q[0]-p[0])*(LAT-p[1])-(q[1]-p[1])*(LON-p[0])
Diu=(70.98,20.71); Daman=(72.83,20.41)
north_of_mouth = side(Diu,Daman)>0   # left of W->E line = north
ABCD=[(72.302793,21.633947),(72.325500,21.592459),(72.387767,21.506212),(72.623993,21.338400)]
Govt=[(72.0598,21.8067),(72.6475,21.8071)]
def north_poly(line,w_ext,e_ext):
    pts=[w_ext]+line+[e_ext,(73.5,22.6),(71.0,22.6)]
    return Path(pts).contains_points(np.c_[LON.ravel(),LAT.ravel()]).reshape(LON.shape)
inABCD=north_poly(ABCD,(72.20,21.75),(72.75,21.25))
inGovt=north_poly(Govt,(71.95,21.8067),(72.75,21.8071))
seed=(np.abs(lat-20.75).argmin(), np.abs(lon-72.0).argmin())
def stats(mask,name,level=0.0):
    water=(z<level)&mask
    lab,_=ndimage.label(water)
    k=lab[seed]; comp=lab==k
    A=cell[comp].sum(); V=((level-z[comp])*cell[comp]).sum()/1000
    print(f"{name:40s} level {level:+.0f}: area {A:8.0f} km2  vol {V:7.1f} km3  mean depth {V/A*1000:6.2f} m")
    return comp
for lv in (0.0,5.0):
    stats(north_of_mouth,"1 No project (Diu-Daman to head)",lv)
    stats(north_of_mouth&~inABCD,"2 Seaward of Kuda-Dandi",lv)
    stats(north_of_mouth&~inGovt,"3 Seaward of Govt line",lv)
print("---- +5 m with shoreline domain limits ----")
from scipy.ndimage import distance_transform_edt
dy=np.radians(d)*R
for name,m in [("1 No project",north_of_mouth),("2 Seaward Kuda-Dandi",north_of_mouth&~inABCD),("3 Seaward Govt",north_of_mouth&~inGovt),("  Kuda-Dandi reservoir",north_of_mouth&inABCD)]:
    if "reservoir" in name:
        w0=(z<0)&m; lab,_=ndimage.label(w0); sizes=np.bincount(lab.ravel()); sizes[0]=0; base=lab==sizes.argmax()
    else:
        base=stats(m,name+" (MSL)",0.0)
    # distance in km from MSL water (anisotropic approx at 21.3N)
    dist=distance_transform_edt(~base,sampling=(dy,dy*np.cos(np.radians(21.3))))
    for lim in (1,3,None):
        dom=m&((dist<=lim) if lim else True)
        w=(z<5)&dom; lab,_=ndimage.label(w); comp=lab==lab[np.where(base)[0][0],np.where(base)[1][0]]
        A=cell[comp].sum(); V=((5-z[comp])*cell[comp]).sum()/1000
        print(f"{name:26s} +5 m, domain {str(lim)+' km' if lim else 'no limit':9s}: area {A:7.0f} km2 vol {V:6.1f} km3 mean {V/A*1000:5.2f} m")
