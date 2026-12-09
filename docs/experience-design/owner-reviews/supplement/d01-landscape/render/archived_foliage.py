"""Review-only edit of the A foliage meshes. Input/output are metres, triangle soup, 15 float32 per vertex."""
from pathlib import Path
import argparse
import hashlib
import json
import numpy as np

LEAF = [11,12,13,23,24,25]
CAPTURE = {
    "wood": "7e9fcf9003f8f331b743589aa92618bac74e7fa6999a76880e7da9f566473d4a",
    "leaves": "3a971b12162acfe317dd4f020bcd58196f0189450d6597b1f418c571a5603b5f",
}
FACES = [[0,1,2],[0,2,3]]

def norm(v):
    return v / np.maximum(1e-9, np.linalg.norm(v, axis=-1, keepdims=True))

def edit(source):
    mesh = source.copy().reshape(-1,3,15)
    select = np.isin(mesh[:,0,8],LEAF)
    pair = mesh[select].reshape(-1,2,3,15)
    assert np.array_equal(pair[:,0,0,:3],pair[:,1,0,:3])
    assert np.array_equal(pair[:,0,2,:3],pair[:,1,1,:3])
    corners = np.stack([pair[:,0,0,:3],pair[:,0,1,:3],pair[:,0,2,:3],pair[:,1,2,:3]],axis=1)
    # Fix both vertices on the original insertion edge. The outboard edge retains
    # its length profile and azimuth. Only its plane and opening angle change.
    start = corners[:,0]
    axis = norm(corners[:,1]-start)
    radial = corners-start[:,None]
    along = (radial*axis[:,None]).sum(-1,keepdims=True)*axis[:,None]
    leaf_direction = norm((radial-along)[:,2:4].mean(1))
    base_normal = norm(np.cross(axis,leaf_direction))
    distance = ((radial-along)*leaf_direction[:,None]).sum(-1,keepdims=True)
    material = pair[:,0,0,8].astype(int)
    pos = np.rint(start*64).astype('int64')
    seed = (pos[:,0]*73856093 ^ pos[:,1]*19349663 ^ pos[:,2]*83492791) % 65521
    # Only rotate selected quads: retain the source's unperturbed windows.
    angles = np.where(seed%5==0,0.,np.where(seed%2,1.,-1.)*(18.+(seed%31)))
    angles *= np.where(np.isin(material,[12,24]),1.0,.81)
    theta = np.deg2rad(angles)[:,None]
    ray = np.cos(theta)*leaf_direction+np.sin(theta)*base_normal
    result = start[:,None]+along+distance*ray[:,None]
    result[:,:2] = corners[:,:2]
    assert np.isfinite(result).all()
    # Unit tangent/bitangent, 64 px atlas representing 4 metres in each axis.
    surface_normal=norm(np.cross(axis,ray))
    surface_normal=np.where(surface_normal[:,1:2]<0,-surface_normal,surface_normal)
    pair[:,:,:,:3] = result[:,FACES]
    pair[:,:,:,3:6] = surface_normal[:,None,None]
    pair[:,:,:,6] = np.einsum('nqk,nk->nq',result,axis)[:,FACES]/4
    pair[:,:,:,7] = np.einsum('nqk,nk->nq',result,ray)[:,FACES]/4
    mesh[select]=pair.reshape(-1,3,15)
    assert np.array_equal(mesh[~select],source.reshape(-1,3,15)[~select])
    original_source = source.reshape(-1,3,15)[select].reshape(-1,2,3,15)
    assert np.array_equal(pair[:,0,:2,:3],original_source[:,0,:2,:3])
    return mesh.reshape(source.shape),{"leaf_quads":len(pair),"wood_triangles":int((~select).sum()),
        "max_plane_error_m":float(np.max(abs(((result-start[:,None])*surface_normal[:,None]).sum(-1)))),
        "identical_edge_vertices":2*len(pair)}

def generate(src, dest):
    dest.mkdir(parents=True,exist_ok=True)
    record={}
    for filename,checksum in CAPTURE.items():
        source=np.load(src/(filename+'.npy'),mmap_mode='r')
        actual=hashlib.sha256(source).hexdigest()
        if actual!=checksum: raise ValueError((filename,actual,checksum))
        result,metrics = edit(source)
        np.save(dest/(filename+'.npy'),result)
        record[filename]={**metrics,'source_buffer_sha256':actual,'result_buffer_sha256':hashlib.sha256(result).hexdigest()}
    return record

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source',type=Path);parser.add_argument('output',type=Path)
    args=parser.parse_args()
    record=generate(args.source,args.output)
    (args.output/'geometry.json').write_text(json.dumps(record,indent=2)+'\n')
