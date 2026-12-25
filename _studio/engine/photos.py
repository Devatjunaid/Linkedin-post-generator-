"""Download Pexels photos: python3 engine/photos.py key=id ... -> assets/photos (1600px) + photos_pdf (1150px)."""
import os, sys, subprocess
from PIL import Image
A = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets')
for arg in sys.argv[1:]:
    k, i = arg.split('=')
    hi = os.path.join(A, 'photos', k + '.jpg')
    url = f'https://images.pexels.com/photos/{i}/pexels-photo-{i}.jpeg?auto=compress&cs=tinysrgb&w=1600'
    r = subprocess.run(['curl', '-sfL', '-o', hi, url])
    if r.returncode or not os.path.exists(hi) or os.path.getsize(hi) < 20000:
        print('FAIL', k, i); continue
    im = Image.open(hi).convert('RGB'); im.save(hi, quality=80)
    im2 = im.copy(); im2.thumbnail((1150, 1150)); im2.save(os.path.join(A, 'photos_pdf', k + '.jpg'), quality=72)
    with open(os.path.join(A, 'photos', 'SOURCES.txt'), 'a') as f:
        f.write(f'{k} {i}\n')
    print('ok', k, im.size)
