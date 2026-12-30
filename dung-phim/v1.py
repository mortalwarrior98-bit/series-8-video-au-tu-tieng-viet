import asyncio,os,subprocess,json,edge_tts
O='../video-1/';W='v1/';os.makedirs(W,exist_ok=True)
S=[
("Mở đầu","Bạn đưa 1.000 AUD qua quầy, nhận lại một ô vuông bé xíu; dấu hỏi hiện ra",
"Bạn đưa ra một nghìn đô la Úc. Đổi lại, bạn không cầm được thứ gì trên tay. Không hộp, không chìa khóa, chỉ có một dòng chữ trong điện thoại. Vậy mà từ giây phút đó, bạn là chủ của một công ty. Chủ kiểu gì mà lạ vậy?"),
("Chia công ty","Quán cà phê tách thành lưới ô vuông; dòng 1.000.000 × 5 AUD = 5 triệu AUD",
"Hãy tưởng tượng một công ty tên là Cà phê Sao Nam. Cả công ty đáng giá năm triệu đô. Bạn đâu có năm triệu. Thế là công ty tự cắt mình ra thành một triệu miếng bằng nhau. Mỗi miếng giá năm đô. Mỗi miếng đó là một cổ phiếu."),
("Phần của bạn","1.000 ÷ 5 = 200; 200 ô sáng lên; nhãn 0,02%; Bảo ngồi lên quầy, bị mời xuống",
"Một nghìn đô mua được hai trăm miếng. Tức là không phẩy không hai phần trăm công ty. Bạn của bạn, tên Bảo, cũng mua hai trăm miếng. Mua xong, Bảo ra quán đòi uống cà phê miễn phí. Không được đâu. Cổ đông không được lấy đồ trong quán. Bạn thường có quyền biểu quyết, và được chia tiền nếu công ty quyết định chia."),
("Tiền đến từ hai nguồn","Màn hình chia đôi: Giá tăng | Cổ tức",
"Vậy tiền đến từ đâu? Có hai đường. Đường thứ nhất: giá tăng, bạn bán cao hơn lúc mua. Đường thứ hai: công ty chia một phần lợi nhuận cho bạn, gọi là cổ tức. Nhiều công ty trên sàn Úc chia hai lần mỗi năm. Nhưng không ai bắt họ phải chia."),
("Năm tốt","Quán đông khách; giá 5 → 6 AUD; 1.200 + 40; nhãn +240 AUD (+24%)",
"Năm đầu, quán đông nghẹt. Giá một miếng tăng từ năm đô lên sáu đô. Hai trăm miếng của bạn giờ đáng giá một nghìn hai trăm đô. Công ty còn chia hai mươi xu mỗi miếng, bạn nhận thêm bốn mươi đô. Tổng cộng lãi hai trăm bốn mươi đô, tức hai mươi bốn phần trăm. Bảo bắt đầu gọi mình là nhà đầu tư."),
("Năm xấu","Tua lại đầu năm; quán vắng; giá 5 → 3,50 AUD; 700 + 40; nhãn −260 AUD (−26%)",
"Giờ tua lại, và cho năm đó thành năm xấu. Quán vắng. Giá rơi từ năm đô xuống ba đô rưỡi. Hai trăm miếng chỉ còn bảy trăm đô. Cộng bốn mươi đô cổ tức, bạn vẫn lỗ hai trăm sáu mươi đô, tức hai mươi sáu phần trăm. Mà quán đã vắng thì cổ tức cũng có thể bị cắt."),
("Vì sao giá thay đổi","Người mua kéo vạch giá lên, người bán kéo xuống",
"Nhưng ai quyết định cái giá đó? Không phải chủ quán. Là người mua và người bán. Nhiều người chịu trả cao hơn thì giá đi lên. Nhiều người muốn bán mà ít người mua thì giá đi xuống."),
("Rủi ro lớn nhất","Quán đóng cửa; hàng chờ nhận tiền, chủ nợ đứng trước, bạn và Bảo đứng cuối; số chạy về 0",
"Còn tệ nhất thì sao? Quán phá sản. Người ta bán hết bàn ghế, máy pha, rồi chia tiền. Chủ nợ được nhận trước. Cổ đông đứng cuối hàng. Tới lượt bạn, có khi chẳng còn đồng nào. Một nghìn đô thành số không. Nên đừng bao giờ dồn hết tiền vào một công ty."),
("Chốt lại","Ba dòng tóm tắt hiện lần lượt; nguồn ASX; dòng Ví dụ giả định, chưa tính phí và thuế; Bảo cầm hộ chiếc ghế cuối cùng",
"Vậy bạn đã mua cái gì? Một phần của một công ty. Nó có thể sinh tiền từ giá tăng và cổ tức. Nó cũng có thể mất hết. Các con số vừa rồi là giả định, chưa tính phí và thuế. Còn Bảo thì vẫn đứng ở cuối hàng, hỏi xin một cái ghế làm kỷ niệm. Video sau: bấm nút mua thì chuyện gì xảy ra?"),
]
assert 1000/5==200 and 200/1e6==.0002 and 200*6+40-1000==240 and 200*3.5+40-1000==-260
import re,hashlib
os.makedirs('cache',exist_ok=True)
def chunks(t):
  o=[]
  for p in re.split(r'(?<=[.?!]) ',t):
    if o and len(o[-1])+len(p)<110:o[-1]+=' '+p
    else:o.append(p)
  return o
async def one(t,fn):
  c=edge_tts.Communicate(t,'vi-VN-NamMinhNeural',proxy=os.environ.get('HTTPS_PROXY'),boundary='WordBoundary')
  b=[];a=b''
  async for x in c.stream():
    if x['type']=='audio':a+=x['data']
    else:b.append((x['offset']/1e7,x['duration']/1e7,x['text']))
  assert a and b
  json.dump(b,open(fn+'.json','w'),ensure_ascii=False);open(fn+'.mp3','wb').write(a)
sem=asyncio.Semaphore(4)
fnm=lambda t:'cache/'+hashlib.md5(t.encode()).hexdigest()
async def job(t):
  fn=fnm(t)
  if os.path.exists(fn+'.mp3'):return
  async with sem:
    for k in range(5):
      try:return await asyncio.wait_for(one(t,fn),8)
      except Exception as e:print('retry',k,type(e).__name__,t[:30],flush=True);await asyncio.sleep(1)
    print('FAILED',t[:40],flush=True)
async def go():await asyncio.gather(*(job(c) for x in S for c in chunks(x[2])))
asyncio.run(go())
miss=[c for x in S for c in chunks(x[2]) if not os.path.exists(fnm(c)+'.mp3')]
if miss:raise SystemExit(f'{len(miss)} chunks missing; rerun')
R=lambda *a:subprocess.run(a,check=True,capture_output=True,text=True).stdout
rows=[];t=0;L=[]
for i,(n,h,x) in enumerate(S,1):
  b=[];off=0;ps=[]
  for j,c in enumerate(chunks(x)):
    q=json.load(open(fnm(c)+'.json'));end=q[-1][0]+q[-1][1]+0.35;p=f'{W}{i}_{j}.wav'
    R('ffmpeg','-y','-v','error','-i',fnm(c)+'.mp3','-af',f'apad,atrim=0:{end:.3f}','-ar','44100','-ac','1',p)
    b+=[(round(off+u,3),v,w) for u,v,w in q];off+=end;ps.append(f"file '{i}_{j}.wav'")
  json.dump(b,open(f'{W}{i}.json','w'),ensure_ascii=False);open(f'{W}p{i}.txt','w').write('\n'.join(ps))
  R('ffmpeg','-y','-v','error','-f','concat','-i',f'{W}p{i}.txt','-af','apad=pad_dur=0.5',f'{W}{i}.wav')
  d=float(R('ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'{W}{i}.wav'))
  f=lambda s:f'{int(s//60)}:{int(s%60):02d}'
  rows.append(f'## Cảnh {i}. {n} ({f(t)}–{f(t+d)})\n\n**Hình:** {h}\n\n**Lời giảng:** {x}\n');t+=d;L.append(f"file '{i}.wav'")
open(W+'l.txt','w').write('\n'.join(L))
R('ffmpeg','-y','-v','error','-f','concat','-i',W+'l.txt','-af','loudnorm=I=-16:TP=-1.5','-ar','44100','-b:a','160k',O+'loi-giang-video-1.mp3')
md=f'''# Video 1: Cổ phiếu là gì

- **Ý chính:** Cổ phiếu là một phần sở hữu công ty; có thể lãi, có thể mất hết.
- **Thời lượng:** {f(t)} · **Khung:** 16:9 · **Giọng:** Nam Minh
- **Ví dụ:** Công ty giả định "Cà phê Sao Nam", đầu tư 1.000 AUD. Chưa tính phí và thuế.
- Phần **Hình** chỉ mô tả nội dung. Bản dựng dùng phong cách 3D khối đồ chơi theo hai video mẫu. Bảo là nhân vật hư cấu, luôn làm sai để người xem học.

'''+'\n'.join(rows)+'''
## Kiểm tra phép tính

| | Giá | 200 cổ phiếu | Cổ tức (0,20 AUD) | Lãi/lỗ |
|---|---|---|---|---|
| Lúc mua | 5,00 | 1.000 | – | – |
| Năm tốt | 6,00 | 1.200 | 40 | +240 (+24%) |
| Năm xấu | 3,50 | 700 | 40 | −260 (−26%) |

## Nguồn

ASX, "Investing in shares", truy cập ngày 30.12.26: https://www.asx.com.au/investors/learn-about-our-investment-solutions/shares

Dùng cho: khái niệm sở hữu, quyền biểu quyết, cổ tức (nhiều công ty trả hai lần mỗi năm, không bắt buộc), lý do giá tăng, thứ tự thanh toán khi thanh lý. Các con số trong ví dụ là giả định của kịch bản, không phải số liệu ASX.
'''
open(O+'kich-ban-video-1.md','w').write(md);print(f(t),rows[-1][:60])
