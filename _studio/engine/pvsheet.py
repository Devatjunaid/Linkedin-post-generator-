import sys
from PIL import Image
d=sys.argv[1]; out=sys.argv[2]
ims=[Image.open(f'{d}/{f}') for f in ['01_cover.jpg','02_whats_included.jpg','03_inside_pages.jpg','04_in_use.jpg','05_bundle.jpg']]
s=Image.new('RGB',(1920*2+20,1080*3+40),'white')
for i,im in enumerate(ims): s.paste(im,((i%2)*1940,(i//2)*1100))
sq=Image.open(f'{d}/06_thumbnail_square.jpg').resize((1080,1080)); s.paste(sq,(1940+420,2200))
s.resize((s.width*2//5,s.height*2//5)).save(out,quality=82)
