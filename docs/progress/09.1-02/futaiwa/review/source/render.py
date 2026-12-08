"""Draw the review boards from the GitHub checkout; never starts Minecraft."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from model import Model, revised_trees

HERE = Path(__file__).resolve().parent

def terrain(basin):
    mesh = Model()
    for (z,x), material in np.ndenumerate(basin['material']):
        a,b,c,d = basin['corners'][z,x]
        mesh.face([(x,a,z),(x+1,b,z),(x+1,d,z+1),(x,c,z+1)],int(material))
        if x>0:
            _,west,_,west_far = basin['corners'][z,x-1]
            if west!=a or west_far!=c:
                mesh.face([(x,a,z),(x,c,z+1),(x,west_far,z+1),(x,west,z)],5)
        if z>0:
            _,_,north,north_far = basin['corners'][z-1,x]
            if north!=a or north_far!=b:
                mesh.face([(x,a,z),(x+1,b,z),(x+1,north_far,z),(x,north,z)],5)
        water = basin['water'][z:z+2,x:x+2]
        if np.isfinite(water).all() and basin['water_kind'][z,x]:
            mesh.face([(x,water[0,0],z),(x+1,water[0,1],z),
                       (x+1,water[1,1],z+1),(x,water[1,0],z+1)],230)
    return mesh.arrays()

def ground_height(basin,x,z):
    i,j = math.floor(x),math.floor(z)
    u,v = x-i,z-j
    a,b,c,d = basin['corners'][j,i]
    return a+(b-a)*u+(d-b)*v if u>=v else a+(d-c)*u+(c-a)*v

def camera(eye,target,config,clay=False):
    eye,target = np.array(eye,dtype=float),np.array(target,dtype=float)
    forward = target-eye
    forward /= np.linalg.norm(forward)
    right = np.cross(forward,[0.,1.,0.])
    right /= np.linalg.norm(right)
    up = np.cross(right,forward)
    w,h = config['size']
    color = np.empty((h,w,3),dtype='u1')
    color[:] = np.linspace([168,195,203],[226,227,205],h)[:,None,:]
    return dict(eye=eye, basis=np.column_stack((right,up,forward)).copy(),
                sun=np.array(config['sun']),col=color,depth=np.zeros((h,w)),
                focal=h*.5/math.tan(math.radians(config['vfov']*.5)),clay=clay)

def layer(cam, triangles, materials):
    from raster import draw
    # Bounding sphere per triangle conservatively rejects off-screen geometry.
    basis = cam['basis']
    tan_y = cam['depth'].shape[0]/(2*cam['focal'])
    tan_x = cam['depth'].shape[1]/(2*cam['focal'])
    for start in range(0,len(triangles),16384):
        pts = triangles[start:start+16384]
        center = pts.mean(axis=1)
        r = np.max(np.abs(pts-center[:,None,:]),axis=(1,2))*1.733
        v = (center-cam['eye']) @ basis
        use = (v[:,2]+r>.1) & (abs(v[:,0])<=v[:,2]*tan_x+r*math.hypot(1,tan_x)) & (abs(v[:,1])<=v[:,2]*tan_y+r*math.hypot(1,tan_y))
        if use.any():
            draw(pts[use],materials[start:start+len(pts)][use],**cam)

def board(images,labels,path,title):
    w,h = images[0].size
    margin,gap = 14,8
    board = Image.new('RGB',(2*margin+len(images)*w+(len(images)-1)*gap,h+79),(238,236,224))
    pen = ImageDraw.Draw(board)
    pen.text((margin,10),title,fill=(43,59,48),font=ImageFont.load_default(size=19))
    for i,(image,label) in enumerate(zip(images,labels)):
        x = margin+i*(w+gap)
        board.paste(image,(x,41))
        pen.text((x,49+h),label,fill=(43,59,48),font=ImageFont.load_default(size=15))
    board.quantize(192,dither=Image.Dither.NONE).save(path,optimize=True)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo',type=Path,required=True)
    parser.add_argument('--geometry',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    args = parser.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    config = json.loads((HERE/'scene.json').read_text(encoding='utf-8'))
    docs = args.repo/'docs/progress'
    base = docs/'09.1-02/futaiwa'
    basin = dict(np.load(docs/'09.1-01/futaiwa/terrain/basin.npz'))
    with np.load(base/'meadow/plants/source-inputs-delta.npz') as data:
        records = json.loads(data['f4'].tobytes())['objects']
    shas = json.loads((base/'foot/photos/R/camera.json').read_text(encoding='utf-8'))['geo']['sha256']
    layers = {}
    for key in ('wood','leaves','herbs','shrubs','floor','grass','flowers'):
        rows = np.load(args.geometry/(key+'.npy'),mmap_mode='r')
        if hashlib.sha256(rows).hexdigest()!=shas[key]:
            raise ValueError('Unexpected baseline geometry: '+key)
        layers[key] = (rows[:,:3].reshape(-1,3,3),rows[::3,8].astype('i2'))
    land = terrain(basin)
    def height(x,z):
        return ground_height(basin,x,z)
    crowns = [revised_trees(records,config,height,extend) for extend in (False,True)]
    for view,pose in config['views'].items():
        eye = pose['eye'].copy()
        if view in ('ground','up'):
            eye[1] = height(eye[0],eye[2])+1.62
        common = camera(eye,pose['target'],config)
        layer(common,*land)
        for key in ('floor','herbs','shrubs','grass','flowers'):
            layer(common,*layers[key])
        for key in ('wood','leaves'):
            pts,mats = layers[key]
            keep = ~np.isin(mats,(11,12,13,23,24,25))
            layer(common,pts[keep],mats[keep])
        images = []
        for i in range(3):
            cam = {**common,'col':common['col'].copy(),'depth':common['depth'].copy()}
            if i==0:
                for key in ('wood','leaves'):
                    pts,mats = layers[key]
                    use = np.isin(mats,(11,12,13,23,24,25))
                    layer(cam,pts[use],mats[use])
            else:
                layer(cam,*crowns[i-1])
            images.append(Image.fromarray(cam['col']))
        board(images,['A   Current geometry','B   Leaf masses','C   Leaf masses + five mature trees'],
              args.out/(view+'.png'),{'ground':'01   Forest edge / eye level','up':'02   From the foot / looking up',
              'valley':'03   Valley / opposite slope'}[view])
    from details import render_details
    render_details(config,args.out)
    from profiles import profiles
    profiles(config,args.out,records,layers["wood"],height)

if __name__=='__main__':
    main()
