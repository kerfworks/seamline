# Uso, desde la raiz del repo: python store/screenshots/hacer.py
# Capturas 1920x1080 para la Store (minimo 1366x768): imagen nativa centrada sobre fondo, con titulo.
from PIL import Image, ImageDraw, ImageFont
import sys
src='docs/images/'; out='store/screenshots/'
BG=(24,25,23); TXT=(236,231,222); SUB=(176,170,160); OCRE=(211,154,58)
F=ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf',54); f=ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',30)
def shot(name,title,sub,imgs,gap=40):
    c=Image.new('RGB',(1920,1080),BG); d=ImageDraw.Draw(c)
    d.text((960,92),title,font=F,fill=TXT,anchor='mm'); d.text((960,152),sub,font=f,fill=SUB,anchor='mm')
    ims=[Image.open(src+i).convert('RGB') for i in imgs]
    ims=[im.crop((0,215,im.width-12,im.height)) if i=='hero.jpg' else im for im,i in zip(ims,imgs)]
    area_w,area_h=1760,830-(len(ims)-1)*gap if len(ims)>1 else 830
    if len(ims)==1:
        im=ims[0]; s=min(area_w/im.width,area_h/im.height,1.15); im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
        c.paste(im,((1920-im.width)//2,200+(830-im.height)//2))
    else:
        y=210; labels=[('Windows Span',SUB),('Wallpaper Align',OCRE)]
        for im,(lab,col) in zip(ims,labels):
            h=(830-gap)//2-10; s=h/im.height; im=im.resize((round(im.width*s),h),Image.LANCZOS)
            x=(1920-im.width)//2; c.paste(im,(x,y)); y+=h+gap
    c.save(out+name,quality=92); print(name)
shot('1-hero.jpg','One wallpaper, lined up across every screen','Monitors of different sizes, resolutions and heights',['hero.jpg'])
shot('2-span.jpg','Straight lines stay straight at the seam','Windows places the image by pixels. Wallpaper Align uses real-world size.',['windows-span.jpg','wallpaper-align-span.jpg'])
shot('3-studio.jpg','Pick, place and apply','Favorites, rotation and per-screen color in one window',['app-studio.jpg'])
shot('4-calibrate.jpg','Calibrate once','Height offset, bezel gap, brightness and warmth per display',['app-calibrate.jpg'])
shot('5-enhance.jpg','Enhance small images with local AI','Four free models on your GPU, offline',['enhance.jpg'])
