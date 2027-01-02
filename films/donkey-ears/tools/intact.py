import sys,glob
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
def ok(p):
    try:
        im=Image.open(p); im.load(); return None if im.size==(1080,1920) else p
    except Exception: return p
if __name__=='__main__':
    L=sorted(glob.glob(sys.argv[1]+'/*.png')); 
    with ProcessPoolExecutor(int(sys.argv[2])) as e: bad=[b for b in e.map(ok,L,chunksize=16) if b]
    print(len(L),'files, broken:',bad)
