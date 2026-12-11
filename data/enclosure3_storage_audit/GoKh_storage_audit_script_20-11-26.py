import netCDF4 as nc, numpy as np, heapq
from scipy import ndimage as ndi
d=nc.Dataset('gebco_2026_n22.5_s20.0_w71.0_e73.0.nc')
z=d['elevation'][:].astype(float); lat=d['lat'][:]; lon=d['lon'][:]
R=6371.0088; dd=1/240
cellA=(R*np.radians(dd))*(R*np.cos(np.radians(lat))*np.radians(dd))  # km2 per row
A2=np.repeat(cellA[:,None],len(lon),1)
def ij(la,lo): return int(round((la-lat[0])/dd)), int(round((lo-lon[0])/dd))
P={'A':(21.633947,72.302793),'B':(21.592459,72.325500),'C':(21.506212,72.387767),'D':(21.338400,72.623993)}
def ext(p,q,km):  # point beyond q in direction p->q by km
    dla=q[0]-p[0]; dlo=(q[1]-p[1])*np.cos(np.radians(q[0])); n=np.hypot(dla,dlo)
    s=km/111.2/n; return (q[0]+dla*s, q[1]+(q[1]-p[1])*s)
def wallmask(exkm=10):
    pts=[ext(P['B'],P['A'],exkm),P['A'],P['B'],P['C'],P['D'],ext(P['C'],P['D'],exkm)]
    W=np.zeros(z.shape,bool)
    for p,q in zip(pts[:-1],pts[1:]):
        for t in np.linspace(0,1,4000):
            i,j=ij(p[0]+t*(q[0]-p[0]),p[1]+t*(q[1]-p[1])); W[i,j]=True
    return ndi.binary_dilation(W,iterations=1)
W=wallmask()
seed=ij(21.70,72.40)  # seed in upper-gulf water
st8=np.ones((3,3),bool)
def body(level,buf_km=None):
    wet=(z<level)&~W
    lab,_=ndi.label(wet,structure=st8)
    m=lab==lab[seed]
    if buf_km is not None:
        sea=(z<0)&~W; l2,_=ndi.label(sea,structure=st8); s0=l2==l2[seed]
        dist=ndi.distance_transform_edt(~s0)*0.45  # ~km per cell
        m=m&(dist<=buf_km)
        lab,_=ndi.label(m,structure=st8); m=lab==lab[seed]
    return m
def spill_from(outlet, dom, floor=-24.0):
    # minimax path elevation from outlet within dom (priority flood)
    S=np.full(z.shape,np.inf); i0,j0=outlet
    S[i0,j0]=max(z[i0,j0],floor); h=[(S[i0,j0],i0,j0)]; done=np.zeros(z.shape,bool)
    ni,nj=z.shape
    while h:
        s,i,j=heapq.heappop(h)
        if done[i,j]: continue
        done[i,j]=True
        for di in (-1,0,1):
            for dj in (-1,0,1):
                a,b=i+di,j+dj
                if 0<=a<ni and 0<=b<nj and dom[a,b] and not done[a,b]:
                    ns=max(s,z[a,b],floor)
                    if ns<S[a,b]: S[a,b]=ns; heapq.heappush(h,(ns,a,b))
    return S

# ---- Audit: fixed-domain stage-area-volume and drawdown to the outlet ----
if __name__ == "__main__":
    import csv
    BUF = 3; FRL = 5.0
    D5 = body(FRL, BUF)                       # fixed domain: reservoir at FRL
    C, Dp = P['C'], P['D']; fr = (20.0 - 16.73) / 30.72
    outlet = ij(C[0] + fr*(Dp[0]-C[0]) + 0.012, C[1] + fr*(Dp[1]-C[1]) + 0.012)  # reservoir side, ~km 20
    S = spill_from(outlet, D5); S[~D5] = 0
    tot5 = (np.clip(FRL - z, 0, None) * A2 * D5).sum() / 1000
    with open('GoKh_storage_audit_output.csv', 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['level', 'area_km2', 'volume_km3', 'spread_after_drawdown_km2', 'held_in_pockets_km3', 'drained_from_FRL_km3'])
        for h in range(-4, 6):
            a = (A2 * (D5 & (z < h))).sum(); v = (np.clip(h - z, 0, None) * A2 * D5).sum() / 1000
            held = np.clip(np.maximum(h, S) - z, 0, None) * D5; hv = (held * A2).sum() / 1000
            w.writerow([h, round(a, 1), round(v, 3), round((A2 * (held > 0)).sum(), 1), round(hv - v, 3), round(tot5 - hv, 3)])
    D55 = body(5.5, BUF)
    print('surcharge FRL->MWL km3', round(((np.clip(5.5-z,0,None)-np.clip(5-z,0,None))*A2*D55).sum()/1000, 3))
