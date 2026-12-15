"""Export representative full-size frames from the graded master sequence."""
from pathlib import Path
from PIL import Image
import sys
dest=Path(sys.argv[2]);dest.mkdir(parents=True,exist_ok=True)
for i,key in [(9,'gate'),(185,'avenue'),(233,'sundial'),(371,'auditorium'),(433,'library'),(548,'xuetang'),(654,'third'),(778,'sixth'),(941,'rohm'),(1024,'titles')]:
    Image.open(Path(sys.argv[1])/('%04d.png'%i)).save(dest/('%04d-%s.jpg'%(i,key)),quality=94,subsampling=0,optimize=True)
