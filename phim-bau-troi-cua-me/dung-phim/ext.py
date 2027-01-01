import cv2,glob
U="./tranh-goc/"  # đặt 6 ảnh chụp màn hình vào đây
# crop toạ độ theo ảnh 1320 rộng
k=1320/921
C={1:("331671c3",288,1318),2:("524d0171",504,1103),3:("dac57a73",290,1317),4:("8e533704",289,1317),5:("c3e4e411",290,1317),6:("ecd8ac45",418,1157)}
for i,(f,a,b) in C.items():
    im=cv2.imread(U+f+"-image.jpg"); c=im[int(a*k)+2:int(b*k)-2]; cv2.imwrite(f"o{i}.png",c); print(i,c.shape)
