import sys, subprocess, glob, os, tempfile
from PIL import Image
pdf, out = sys.argv[1], sys.argv[2]; cols = int(sys.argv[3]) if len(sys.argv)>3 else 8
res = int(sys.argv[4]) if len(sys.argv)>4 else 30
first = sys.argv[5] if len(sys.argv)>5 else None; last = sys.argv[6] if len(sys.argv)>6 else None
d = tempfile.mkdtemp()
cmd = ['pdftoppm','-r',str(res),'-png']
if first: cmd += ['-f',first,'-l',last]
subprocess.run(cmd+[pdf, d+'/p'],check=True)
fs = sorted(glob.glob(d+'/p*.png')); ims=[Image.open(f) for f in fs]
w,h = ims[0].size; rows=(len(ims)+cols-1)//cols
s = Image.new('RGB',(cols*(w+8),rows*(h+8)),(90,90,90))
for i,im in enumerate(ims): s.paste(im,((i%cols)*(w+8),(i//cols)*(h+8)))
s.save(out, quality=85)
