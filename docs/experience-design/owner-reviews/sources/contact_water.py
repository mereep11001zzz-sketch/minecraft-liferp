"""Reuse two views from the immutable 91-page document in a water-side inspection."""
from io import BytesIO
import fitz
from PIL import Image, ImageDraw
from owner_figures import canvas, t, ink, muted, water, green, cardbox, DEST, ROOT, save
def build():
    pdf=fitz.open(ROOT.parent/'phase-02-comparison.pdf')
    im,d=canvas()
    for i,xref in enumerate([84,85]):
        x=22+784*i
        shot=Image.open(BytesIO(pdf.extract_image(xref)['image'])).convert('RGB')
        # Both xrefs are the top two drawings on p84 of the archived fcee695 PDF.
        shot=shot.crop((405,174,996,491)).resize((730,392),Image.Resampling.LANCZOS)
        cardbox(d,(x,15,x+766,567))
        t(d,(x+20,32),['A　同じ支溝・供給なし','B　同じ支溝・供給あり'][i],34,ink,True)
        im.paste(shot,(x+18,100))
        t(d,(x+19,507),['同じ地盤に露出した支溝が見える。','右から入った水の終端が左の面に接する。'][i],27,ink)
    t(d,(36,595),'水側の照合単位　同じ接触ID・同じ確定時刻・同じ支溝',32,green,True)
    t(d,(36,668),'終了時の残水 ＝ 開始時の残水 ＋ 流入 − 下流への流出 − 蒸発した液水相当量　[m³]',30,ink)
    t(d,(36,743),'図は位置の比較。体積は水側の受渡記録で照合し、接触と熱交換は同じ番号でD05-Vへ渡す。',26,muted)
    save(im,'d02-contact-water')
if __name__=='__main__':build()
