import sys
from PIL import Image
fs=sys.argv[2:];out=sys.argv[1]
ims=[Image.open(f).resize((292,570)) for f in fs]
n=len(ims);cols=min(4,n);rows=(n+cols-1)//cols
S=Image.new('RGB',(cols*294,rows*572),'white')
for i,im in enumerate(ims):S.paste(im,((i%cols)*294,(i//cols)*572))
S.save(out)
