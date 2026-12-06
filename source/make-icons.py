from pathlib import Path
from PIL import Image,ImageDraw
root=Path(__file__).parent; out=root/'icons';out.mkdir(exist_ok=True)
n=1024;im=Image.new('RGB',(n,n));pix=im.load()
for y in range(n):
 for x in range(n):
  d=min(1,((x-512)**2+(y-410)**2)**.5/700);pix[x,y]=(int(35-23*d),int(61-40*d),int(106-65*d))
d=ImageDraw.Draw(im)
d.ellipse((118,118,906,906),outline='#456299',width=9)
for x,y,c in [(230,236,'#3599ff'),(514,138,'#ff952f'),(791,240,'#62ef82'),(824,664,'#ff89ca'),(512,863,'#ffe45e'),(194,667,'#b35bff')]:
 d.ellipse((x-34,y-34,x+34,y+34),fill=c,outline='#14213b',width=9)
shield=[(512,211),(760,302),(729,570),(651,714),(512,805),(373,714),(295,570),(264,302)]
d.polygon([(x+10,y+17)for x,y in shield],fill='#060d1d');d.polygon(shield,fill='#d5effa');d.line(shield+[shield[0]],fill='#0a152b',width=18,joint='curve')
d.polygon([(512,244),(722,323),(695,559),(624,687),(512,761),(400,687),(329,559),(302,323)],fill='#397fcb')
d.polygon([(512,244),(722,323),(695,559),(624,687),(512,761)],fill='#285d9e')
mask=[(328,394),(416,377),(512,412),(608,377),(696,394),(682,509),(589,538),(512,495),(435,538),(342,509)]
d.polygon(mask,fill='#101b32');d.line(mask+[mask[0]],fill='#071024',width=14,joint='curve')
d.polygon([(366,421),(462,439),(436,478),(373,466)],fill='#e8faff');d.polygon([(658,421),(562,439),(588,478),(651,466)],fill='#e8faff')
d.polygon([(535,540),(459,634),(510,627),(481,709),(577,594),(526,602)],fill='#ffe45e')
for size,name in [(512,'icon-512.png'),(512,'icon-512-maskable.png'),(192,'icon-192.png'),(180,'apple-touch-icon.png'),(64,'favicon-64.png')]:im.resize((size,size),Image.Resampling.LANCZOS).save(out/name)
im.resize((512,512),Image.Resampling.LANCZOS).save(root/'Иконка-лиги.png')
