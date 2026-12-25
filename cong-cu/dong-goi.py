import re,os,shutil,zipfile
G=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));P=G+'/dc-design-agency';S=G+'/dc-design';os.makedirs(G+'/dist',exist_ok=True)
shutil.rmtree(S,ignore_errors=True);os.makedirs(S+'/references/nhan-vien')
for f in os.listdir(P+'/agents'):
    t=open(f'{P}/agents/{f}').read().split('---\n',2)[2].strip()
    open(f'{S}/references/nhan-vien/{f}','w').write(t+'\n')
shutil.copy(P+'/skills/quan-ly/ho-so-cong-ty-mau.md',S+'/references/')
t=open(P+'/skills/quan-ly/SKILL.md').read().split('---\n',2)[2]
def r(a,b):
    global t
    assert t.count(a)==1,(a,t.count(a)); t=t.replace(a,b)
r('Yêu cầu: $ARGUMENTS\n\nNếu dòng trên trống và cuộc trò chuyện chưa có việc nào','Nếu cuộc trò chuyện chưa có việc nào')
r('Gọi bằng công cụ Agent, `subagent_type` là `dc-design-agency:<mã>`.','''Mỗi nhân viên có một file hướng dẫn: `references/nhan-vien/<mã>.md`. Chỉ đọc file của người được giao việc.

- **Có công cụ gọi agent phụ** (Agent hoặc Task): gọi một agent cho mỗi nhân viên, trong lời giao ghi đường dẫn đầy đủ tới file hướng dẫn và yêu cầu đọc nó trước.
- **Không có**: bạn lần lượt làm từng vai theo file hướng dẫn. Đến vai `kiem-duyet`, mở lại sản phẩm và so với brief từ đầu, như thể người khác làm ra nó. Nói với chủ là bản này do chính bạn tự soát.
- **Không ghi được file**: đưa kết quả thẳng vào cuộc trò chuyện, bỏ qua các bước tạo thư mục.''')
r('`${CLAUDE_SKILL_DIR}/ho-so-cong-ty-mau.md`','`references/ho-so-cong-ty-mau.md` của skill này')
r('Mỗi nhân viên được gọi đều tốn','Mỗi nhân viên tham gia đều tốn')
d='Công ty quảng cáo AI DC DESIGN, gồm 1 quản lý và 10 nhân viên (tư vấn báo giá, chiến lược, ý tưởng, viết nội dung, thiết kế, menu và biển hiệu, video, mạng xã hội, chạy quảng cáo, kiểm duyệt). Dùng khi người dùng nhắc "DC Design", "quản lý DC", "giao việc cho đội", hoặc cần làm chiến dịch, poster, banner, bài đăng, menu, bảng giá, biển hiệu, kịch bản video, lịch đăng, kế hoạch quảng cáo hay báo giá cho khách, kể cả khi họ chỉ dán tin nhắn của khách.'
assert len(d)<1024
open(S+'/SKILL.md','w').write(f'---\nname: dc-design\ndescription: {d}\n---\n{t}')
with zipfile.ZipFile(G+'/dist/dc-design.skill','w',zipfile.ZIP_DEFLATED) as z:
    for a,_,fs in os.walk(S):
        for f in sorted(fs): p=os.path.join(a,f); z.write(p,os.path.relpath(p,G))
with zipfile.ZipFile(G+'/dist/dc-design-agency.plugin','w',zipfile.ZIP_DEFLATED) as z:
    for a,_,fs in os.walk(P):
        for f in sorted(fs): p=os.path.join(a,f); z.write(p,os.path.relpath(p,P))
