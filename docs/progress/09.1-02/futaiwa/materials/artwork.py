import numpy as np
from PIL import Image, ImageDraw

def artwork(layers):
    # Four translucent planes, each painted at 16×16 stencil scale and then
    # sampled by the archived shader to the actual physical 16 px/m face size.
    out=layers.copy()
    for mid in (15,16,17,18):
        im=Image.new('RGBA',(16,16),(0,0,0,0))
        d=ImageDraw.Draw(im)
        if mid==15:
            for poly,color in [
              ([(1,8),(5,10),(8,14),(7,15),(4,13)],'#748346'),
              ([(13,6),(12,12),(9,15),(7,15),(9,11)],'#83914b'),
              ([(4,3),(6,5),(8,12),(9,14),(7,15),(6,11)],'#9ba459'),
              ([(8,1),(10,4),(9,12),(8,15),(7,14),(8,10)],'#a5ad63'),
              ([(15,10),(13,13),(10,15),(8,15),(11,12)],'#818e48')]:
                d.polygon(poly,fill=color)
        elif mid==16:
            for end,control,c in [((0,7),(4,8),'#4c734a'),((15,6),(11,7),'#587c4a'),((3,2),(6,4),'#688b50'),((12,1),(10,3),'#789751'),((7,0),(8,4),'#628549')]:
                end=np.array(end);ctrl=np.array(control);base=np.array((8,15));points=[]
                for t in np.linspace(0,1,9):
                    p=((1-t)**2*base+2*(1-t)*t*ctrl+t*t*end).round().astype(int);points.append(tuple(p))
                d.line(points,fill=c,width=1)
                for n in (2,4,6):
                    x,y=points[n];dx=-1 if end[0]<8 else 1
                    d.line((x-2,y-1,x+2,y+dx),fill=c,width=2)
        elif mid==17:
            for low,upper,col in [(7,(2,3),'#73844b'),(8,(5,1),'#9da363'),(7,(9,0),'#8b9a58'),(9,(14,3),'#748b50'),(8,(11,6),'#a5ad69')]:
                d.line((low,15,*upper),fill=col,width=1)
                if upper in [(5,1),(14,3)]:d.line((upper[0],upper[1],upper[0],upper[1]+2),fill='#79684a',width=1)
        else:
            d.polygon([(1,7),(4,8),(8,14),(6,15),(3,13)],fill='#748d48')
            d.polygon([(13,5),(12,10),(9,14),(7,15),(8,10)],fill='#88a055')
            d.polygon([(7,2),(9,5),(9,11),(8,14),(6,10)],fill='#91a65b')
        out[mid]=np.array(im.resize((64,64),Image.Resampling.NEAREST))
    return out
