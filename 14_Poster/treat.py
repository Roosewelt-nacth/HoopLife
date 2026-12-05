"""Photo treatments for the HoopLife poster. Usage: python treat.py   (writes assets/*.png)"""
import numpy as np, cv2, os
HERE=os.path.dirname(os.path.abspath(__file__))
MEDIA=os.path.join(HERE,'..','12_Site','media')
rng=np.random.default_rng(7)

def load(name):
    return cv2.imread(os.path.join(MEDIA,name))

def grain(g,amt):
    n=rng.normal(0,amt,g.shape).astype(np.float32)
    return np.clip(g+n,0,1)

def whiteout(img,scale=1.0,invert=True,gamma=1.6,lo=0.18,hi=0.85,gr=0.10,blur=1.2):
    """thermal/white-out look: luminance -> inverted -> crushed curve -> grain -> ash tint on black"""
    if scale!=1: img=cv2.resize(img,None,fx=scale,fy=scale,interpolation=cv2.INTER_CUBIC)
    g=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY).astype(np.float32)/255
    g=cv2.createCLAHE(clipLimit=2.5,tileGridSize=(6,6)).apply((g*255).astype(np.uint8)).astype(np.float32)/255
    if blur: g=cv2.GaussianBlur(g,(0,0),blur)
    if invert: g=1-g
    g=np.clip((g-lo)/(hi-lo),0,1)**gamma
    glow=cv2.GaussianBlur(g,(0,0),14)
    g=np.clip(g+0.55*glow,0,1)
    g=grain(g,gr)
    # ash/blue-white tint on black
    out=np.stack([g*0.96,g*0.93,g*0.90],axis=-1)  # BGR: slightly cool
    return (out*255).astype(np.uint8)

if __name__=='__main__':
    import qrcode
    os.makedirs(os.path.join(HERE,'assets'),exist_ok=True)
    A=lambda n:os.path.join(HERE,'assets',n)
    cv2.imwrite(A('lineup.png'),whiteout(load('g-ev1-lineup.jpg'),lo=0.30,hi=0.97,gamma=1.7,gr=0.09))
    cv2.imwrite(A('crowd.png'),whiteout(load('crowd.jpg'),scale=1.0,lo=0.50,hi=1.0,gamma=2.0,gr=0.10,blur=1.0))
    q=qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M,box_size=12,border=2)
    q.add_data('https://chat.whatsapp.com/LIKbyd52Dhb7I6k0IN77Vp');q.make(fit=True)
    q.make_image(fill_color='#0B0B0C',back_color='#EDEBE7').save(A('qr.png'))
