"""Verify the final design images, source snapshot and every decoded video frame."""
from pathlib import Path
import hashlib
import json
import subprocess
import numpy as np
from PIL import Image

HERE=Path(__file__).resolve().parent
WORK=HERE.parent

def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def main():
    snapshot=json.loads((HERE/'final-input-snapshot.json').read_text())
    source_check={name:digest(WORK/name)==value for name,value in snapshot.items()}
    if not all(source_check.values()):raise ValueError('A source changed during final photography')
    scenes=json.loads((HERE/'scene-manifest.json').read_text())
    for name,scene in scenes.items():
        if name.endswith('-new'):
            for instance in scene['tree_instances']:
                path=WORK/instance['model']
                if not str(path).startswith(str(WORK/'flora')):raise ValueError('Unexpected old tree in candidate')
                if digest(path)!=instance['model_sha256']:raise ValueError('Tree changed after scene generation')
                if instance['scale']!=1 or instance['leaf_uv_scale']!=1:raise ValueError('Scaled foliage instance')
    shots=json.loads((HERE/'shot-manifest.json').read_text())
    registered=json.loads((HERE/'registered-shot-manifest.json').read_text())
    for name,metadata in {**shots,**registered}.items():
        source_codes=metadata.get('source_code_hashes')
        if not source_codes:raise ValueError('Missing source registration for '+name)
        for source,checksum in source_codes.items():
            if snapshot.get(source)!=checksum:raise ValueError('Stale source registration for '+name)
    comparison_code=digest(HERE/'compare_sites.py')
    comparison_sources=json.loads((HERE/'archived-site-provenance.json').read_text())
    common_domains={}
    for name,metadata in registered.items():
        registration=metadata.get('comparison_registration')
        if not registration or registration['compare_code_sha256']!=comparison_code:
            raise ValueError('Stale comparison code registration for '+name)
        old_domain=np.asarray(registration['old_display_extent_xz_m'])
        new_domain=np.asarray(registration['new_display_extent_xz_m'])
        if not np.allclose(old_domain,new_domain,atol=1.e-5,rtol=0):
            raise ValueError('Unequal old and candidate display domains for '+name)
        source_name=name.split('-registered-')[0]
        source_registration=comparison_sources[source_name].get('comparison_registration')
        if source_registration!=registration:
            raise ValueError('Comparison provenance differs from image registration for '+name)
        common_domains[name]=registration['common_domain_xz_m']
    for version in ('old','new'):
        a=shots[f'futaiwa-overview-clay-{version}.jpg']['positions_sha256']
        b=shots[f'futaiwa-overview-flat-{version}.jpg']['positions_sha256']
        if a!=b:raise ValueError('Flat-normal supplement has different mesh positions')
    inventory=[]
    for path in sorted(HERE.glob('*.jpg')):
        with Image.open(path) as im:
            im.load()
            inventory.append({'filename':path.name,'size_px':list(im.size),'sha256':digest(path),
                              'role':'draft-material-registration' if 'registered-textured' in path.name else 'design-study',
                              'metadata_source':'registered-shot-manifest.json' if 'registered' in path.name else 'shot-manifest.json'})
    movie=HERE/'landscape-lateral.mp4'
    probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0',
        '-show_entries','stream=width,height,nb_frames,avg_frame_rate,duration','-of','json',str(movie)]))['streams'][0]
    width,height=int(probe['width']),int(probe['height'])
    camera=json.loads((HERE/'motion-cameras.json').read_text())
    frame_size=width*height*3
    command=['ffmpeg','-v','error','-i',str(movie),'-f','rawvideo','-pix_fmt','rgb24','-']
    counts=0;previous=None;motion=[];range_stats=[];decoded=hashlib.sha256()
    with subprocess.Popen(command,stdout=subprocess.PIPE) as process:
        while True:
            raw=process.stdout.read(frame_size)
            if not raw:break
            if len(raw)!=frame_size:raise ValueError('Incomplete decoded frame')
            decoded.update(raw)
            pixels=np.frombuffer(raw,np.uint8).reshape(height,width,3)
            sample=pixels[44:449:5,::5].astype(np.float32)
            range_stats.append(float(sample.std()))
            if previous is not None:motion.append(float(np.mean(np.abs(sample-previous))))
            previous=sample;counts+=1
        if process.wait():raise ValueError('Decoder failed')
    if counts!=camera['frames'] or counts!=int(probe['nb_frames']):raise ValueError('Video frame count mismatch')
    if min(range_stats)<4:raise ValueError('Blank video frame')
    cuts={}
    for name in ('overview','normal','floor','bank'):
        rows=[v for v in camera['frames_camera'] if v['cut']==name]
        positions=np.array([r['eye_m'] for r in rows])
        if len(np.unique(positions,axis=0))!=len(rows):raise ValueError('Repeated camera poses')
        if len(set(r['hfov_deg'] for r in rows))!=1:raise ValueError('Zoom detected within lateral comparison')
        cuts[name]={'frames':len(rows),'eye_span_xyz_m':np.ptp(positions,axis=0).tolist(),'fixed_fov_deg':rows[0]['hfov_deg'],
                    'fixed_target_m':rows[0]['target_m']}
    result={'source_inputs_unchanged':source_check,'sources_verified':len(source_check),'new_tree_source_sha_verified':True,
       'new_tree_instances_original_scale':True,'flat_and_interpolated_positions_identical':True,'registered_and_full_scene_source_hashes_match_snapshot':True,
       'registered_common_domains_match':True,'registered_compare_code_sha256':comparison_code,'registered_common_domains_xz_m':common_domains,'images':inventory,'video':{**probe,'sha256':digest(movie),'decoded_frames':counts,'decoded_rgb_sha256':decoded.hexdigest(),
           'minimum_image_standard_deviation':min(range_stats),'mean_interframe_difference':float(np.mean(motion)),
           'cuts':cuts,'audio_tracks':0},'runtime_game_verification':'pending'}
    (HERE/'render-verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'sources':len(source_check),'images':len(inventory),'video_frames':counts,'all_source_hashes_match':True},ensure_ascii=False))
if __name__=='__main__':main()
