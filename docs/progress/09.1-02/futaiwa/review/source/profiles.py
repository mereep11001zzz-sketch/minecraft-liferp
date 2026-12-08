"""Three existing oak IDs, photographed at one scale for the age comparison."""
import numpy as np
from PIL import Image
from model import Model, revised_trees

def profiles(config,out,records,wood,ground,make_crowns=revised_trees):
    from render import camera,layer,board
    interval_start,interval_end = 135588,135828
    added = 1398-(interval_end-interval_start)
    images, plain, labels = [], [], []
    for key,name in [('R040-084','Young'),('T044-084','Standard'),('T044-079','Large proposal')]:
        tree = records[key]
        point = np.array(tree['origin'])
        a,b = tree['new']
        if a>=interval_end:
            a,b = a+added,b+added
        elif b>interval_start:
            raise ValueError('Selected tree overlaps the R root replacement')
        pts, mats = wood[0][a//3:b//3],wood[1][a//3:b//3]
        keep = np.isin(mats,(8,9,10))
        crown, leaves = make_crowns({key:tree},config,ground,True)
        cam = camera([0,5.8,12],[0,5.8,0],config)
        screen = Model()
        screen.quad([0,-.025,0],[15,0,0],[0,0,5],7)
        for y in range(0,15):
            screen.quad([-4,y,0],[.17,0,0],[0,.021,0],9)
        screen.quad([-4,7,0],[.018,0,0],[0,7,0],9)
        layer(cam,*screen.arrays())
        layer(cam,(pts[keep]-point).astype('f4'),mats[keep])
        layer(cam,(crown-point).astype('f4'),leaves)
        images.append(Image.fromarray(cam['col']))
        cam = camera([0,5.8,12],[0,5.8,0],config,clay=True)
        layer(cam,*screen.arrays())
        layer(cam,(pts[keep]-point).astype('f4'),mats[keep])
        layer(cam,(crown-point).astype('f4'),leaves)
        plain.append(Image.fromarray(cam['col']))
        labels.append(name+'   /   '+key)
    board(images,labels,out/'profiles.png','06   Oak profiles / metre marks / common scale')
    board(plain,labels,out/'profiles-clay.png','07   Plain material / metre marks / common scale')
