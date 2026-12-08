"""Narrow the revision-2 surface change with a native-pixel mask at each site."""
import numpy as np
from scipy.ndimage import distance_transform_edt, gaussian_filter, map_coordinates

def finish(basin, role, plants, old, sites):
    base,proposal,forest,region=old
    z,x=np.indices(role.shape)
    cx,cz=x//16,z//16
    roots=np.zeros(role.shape,dtype=bool)
    for plant in plants['grass']:
        px,pz=np.floor(plant[:2]*16).astype(int)
        roots[pz,px]=True
    distance=distance_transform_edt(~roots)/16
    stone=base==5
    rock_distance=distance_transform_edt(~stone)/16
    # Do not colour a sun-facing crest as moss. A concavity proxies retained soil.
    ground=basin['ground'][:128,:112]
    hollow=(gaussian_filter(ground,.85)-ground)[cz,cx]
    rng=np.random.default_rng(9137)
    pattern=map_coordinates(rng.random((259,227)),[z/8,x/8],order=1,mode='nearest')
    narrow=np.zeros_like(region)
    out=base.copy()
    changed={}
    for key,site in sites.items():
        tx,tz=site['target']
        area=((x+.5)/16-tx)**2+((z+.5)/16-tz)**2 < site['radius']**2
        # Preserve 1/16 m pixels. Existing short-grass shoulder cells are valid
        # contacts even when no tall C grass grows beside the compacted tread.
        short=(proposal==234)&((distance<.38+.24*pattern)|np.isin(role,(2,3,5)))
        tuft=(proposal==235)&(distance<.19+.19*pattern)
        fines=(proposal==237)&(rock_distance<.16+.26*pattern)&~stone
        moss=(proposal==236)&(hollow>.005)&(pattern>.45)&(basin['sun'][cz,cx]<.62)
        if key=='shoulder':
            keep=(short|tuft)&(pattern>.23)
        elif key=='slope':
            keep=(short|tuft|fines|moss)&(pattern>.19)
        else:
            keep=(short|tuft|fines|moss|((base==53)&(proposal==237)&(pattern>.60)))
        mask=area&keep
        out[mask]=proposal[mask]
        narrow|=mask
        changed[key]=int(np.count_nonzero(area&(out!=base)))
    protected=(role==1)|(basin['path_distance'][cz,cx]<=.65)|(basin['water_kind'][cz,cx]>0)|np.isin(role,(11,12))
    assert not np.any((out!=base)&(protected|~region))
    return (base,out,forest,region),changed
