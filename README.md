# cong-ty-ai-quang-cao

Công ty quảng cáo AI DC DESIGN cho Claude: 1 quản lý và 10 nhân viên.

| Thư mục | Nội dung |
|---|---|
| `dc-design-agency/` | Plugin, mỗi nhân viên là một agent. Đây là bản gốc để sửa. |
| `dc-design/` | Skill, tạo ra từ plugin. Không sửa trực tiếp. |
| `vi-du/` | Poster chạy thử cho một khách giả định. |
| `cong-cu/dong-goi.py` | Tạo lại skill và đóng gói cả hai vào `dist/`. |

Sau khi sửa plugin, chạy:

```bash
python3 cong-cu/dong-goi.py
```

Rồi tải `dist/dc-design.skill` hoặc `dist/dc-design-agency.plugin` lên Claude. Chỉ cần dùng một trong hai.

Repo này công khai. `ho-so-cong-ty.md` (bảng giá) và `du-an/` (việc của khách) được bỏ qua, không đưa lên.
