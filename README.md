# Hoàn thiện hồ sơ Phòng cháy chữa cháy (PCCC) và phương án thoát nạn cơ sở

> **Nhóm chuyên môn:** Sản xuất, Chất lượng, ISO & An toàn | **Kho độc lập:** `vbc-official/mfg-fire-safety-pccc-facility` | **Giấy phép:** MIT

Rà soát và hoàn thiện bộ hồ sơ quản lý Phòng cháy chữa cháy (PCCC) và Cứu nạn cứu hộ (CNCH) tại nhà máy, kiểm tra hệ thống báo cháy/chữa cháy, lập phương án thoát nạn và tổ chức thực tập định kỳ.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Hoàn thiện hồ sơ Phòng cháy chữa cháy (PCCC) và phương án thoát nạn cơ sở** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Nhà máy, kho bãi cần hoàn thiện hồ sơ theo dõi quản lý PCCC & CNCH định kỳ để phục vụ kiểm tra của Cảnh sát PCCC hoặc khách hàng đánh giá.
- Cần xây dựng hoặc cập nhật Phương án chữa cháy, Phương án thoát nạn khi thay đổi mặt bằng xưởng, mở rộng kho chứa hàng dễ cháy.
- Cần lập kế hoạch kiểm tra, bảo dưỡng phương tiện PCCC và tổ chức huấn luyện, diễn tập cho đội PCCC cơ sở.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `mfg-fire-safety-pccc-facility` để thực hiện: Hoàn thiện hồ sơ Phòng cháy chữa cháy (PCCC) và phương án thoát nạn cơ sở."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Hoàn thiện hồ sơ Phòng cháy chữa cháy (PCCC) và phương án thoát nạn cơ sở."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Hoàn thiện hồ sơ Phòng cháy chữa cháy (PCCC) và phương án thoát nạn cơ sở."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Luật Phòng cháy và chữa cháy (sửa đổi bổ sung) và Luật Phòng cháy, chữa cháy và cứu nạn, cứu hộ số 55/2024/QH15 (có hiệu lực theo lộ trình quy định).
- Nghị định 136/2020/NĐ-CP và Nghị định 50/2024/NĐ-CP sửa đổi bổ sung một số điều về công tác PCCC và CNCH.
- Quy chuẩn kỹ thuật quốc gia QCVN 06:2022/BXD (An toàn cháy cho nhà và công trình) và TCVN 3890:2023 về trang bị phương tiện PCCC.

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Thông tin pháp lý và quy mô cơ sở** | Diện tích nhà xưởng/kho, số tầng, ngành nghề sản xuất, hồ sơ thẩm duyệt thiết kế và văn bản nghiệm thu về PCCC (nếu thuộc diện). |
| **Bản vẽ mặt bằng và lối thoát nạn** | Vị trí các cửa thoát hiểm, cầu thang, đèn Exit, đèn chiếu sáng sự cố, điểm tập kết an toàn bên ngoài. |
| **Danh mục phương tiện PCCC hiện có** | Số lượng bình chữa cháy xách tay (bột, CO2), họng nước vách tường, hệ thống Sprinkler, tủ báo cháy trung tâm, máy bơm chữa cháy. |
| **Danh sách Đội PCCC cơ sở** | Quyết định thành lập đội PCCC cơ sở và danh sách nhân sự đã được huấn luyện nghiệp vụ PCCC. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Thông tin pháp lý và quy mô cơ sở": "<Diện tích nhà xưởng/kho, số tầng, ngành nghề sản>",
  "Bản vẽ mặt bằng và lối thoát nạn": "<Vị trí các cửa thoát hiểm, cầu thang, đèn Exit, >",
  "Danh mục phương tiện PCCC hiện có": "<Số lượng bình chữa cháy xách tay (bột, CO2), họn>",
  "Danh sách Đội PCCC cơ sở": "<Quyết định thành lập đội PCCC cơ sở và danh sách>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Lập và chuẩn hóa Sổ theo dõi công tác PCCC & CNCH cơ sở
  - Tập hợp các văn bản pháp lý cốt lõi: Quyết định ban hành Nội quy PCCC, Quyết định thành lập Đội PCCC cơ sở, Giấy chứng nhận thẩm duyệt & nghiệm thu PCCC (nếu có), Giấy chứng nhận bảo hiểm cháy nổ bắt buộc.
  - Lập Sổ theo dõi công tác tuyên truyền, huấn luyện nghiệp vụ và Sổ theo dõi kiểm tra phương tiện PCCC định kỳ hàng tháng.

### Bước 2: Xây dựng Phương án chữa cháy và Phương án cứu nạn cứu hộ
  - Soạn thảo Phương án chữa cháy của cơ sở (theo mẫu quy định tại Nghị định 50/2024/NĐ-CP) kèm sơ đồ mặt bằng chỉ rõ nguồn nước, lối thoát nạn, khu vực chứa chất dễ cháy.
  - Phân công nhiệm vụ cụ thể cho từng tổ trong Đội PCCC cơ sở khi có cháy (Tổ thông tin báo động, Tổ cắt điện, Tổ chữa cháy ban đầu, Tổ hướng dẫn thoát nạn và sơ cứu).

### Bước 3: Kiểm tra điều kiện an toàn thoát nạn và hệ thống kỹ thuật tại hiện trường
  - Kiểm tra đảm bảo 100% cửa thoát hiểm mở theo chiều thoát nạn, không khóa chốt, không bị hàng hóa hoặc pallet che chắn; đèn Exit và đèn sự cố hoạt động khi cúp điện.
  - Kiểm tra áp suất kim đồng hồ bình bột, cân trọng lượng bình CO2, chạy thử máy bơm chữa cháy (điện & diesel) hàng tuần/tháng.

### Bước 4: Tổ chức huấn luyện nghiệp vụ và diễn tập phương án PCCC định kỳ
  - Đảm bảo đội viên PCCC cơ sở được huấn luyện và cấp chứng nhận huấn luyện nghiệp vụ PCCC & CNCH còn hiệu lực.
  - Tổ chức thực tập phương án chữa cháy và thoát nạn toàn nhà máy ít nhất 1 lần/năm (bấm giờ thoát nạn đến điểm tập kết, điểm danh nhân sự) và lập biên bản rút kinh nghiệm.

### Bước 5: Kiểm soát các nguồn gây cháy tại xưởng (Hot Work & Điện)
  - Áp dụng quy trình Cấp phép làm việc phát sinh nhiệt (Hot Work Permit) cho công tác hàn cắt, mài kim loại tại xưởng.
  - Kiểm tra định kỳ tủ điện công nghiệp (vệ sinh bụi, chụp ảnh nhiệt phát hiện điểm phát nóng) và khoảng cách an toàn hàng hóa đến đèn/tủ điện.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Khoảng cách an toàn xếp hàng trong kho: Cách tường/vách tối thiểu 0.5m, cách đầu phun Sprinkler tối thiểu 0.5m - 0.6m, không xếp hàng che khuất bình chữa cháy và tủ điện.
- Kiểm tra bình chữa cháy định kỳ hàng tháng: Kim đồng hồ phải nằm ở vạch xanh (bình bột), tem kiểm tra/bảo dưỡng còn hạn, vòi loa không nứt gãy.
- Mỗi cơ sở phải tổ chức thực tập phương án chữa cháy ít nhất 1 lần/năm và báo cáo kết quả tự kiểm tra an toàn PCCC theo định kỳ 6 tháng.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Khóa trái cửa thoát hiểm bằng ổ khóa hoặc chất pallet hàng hóa chặn ngay trước cửa thoát nạn và họng nước vách tường.
- [!] Đèn Exit và đèn chiếu sáng sự cố bị hỏng pin lưu điện nên tắt ngúm khi thử ngắt cầu dao tổng.
- [!] Bình chữa cháy hết hạn nạp sạc hoặc đặt dưới sàn không có giá đỡ, không có bảng tiêu lệnh/hướng dẫn sử dụng.

### Checklist đầu ra bắt buộc
- [ ] Bộ hồ sơ pháp lý PCCC & CNCH (Nội quy, Quyết định thành lập Đội PCCC, Bảo hiểm cháy nổ bắt buộc, Hồ sơ thẩm duyệt/nghiệm thu nếu có).
- [ ] Phương án chữa cháy và Phương án cứu nạn cứu hộ cơ sở kèm sơ đồ thoát nạn dán tại các khu vực xưởng.
- [ ] Bảng kiểm tra bình chữa cháy, máy bơm, hệ thống báo cháy hàng tháng và Nhật ký chạy thử bơm định kỳ.
- [ ] Biên bản, hình ảnh diễn tập PCCC & thoát nạn hằng năm và Quy trình cấp phép hàn cắt (Hot Work Permit).

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/mfg-fire-safety-pccc-facility.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\mfg-fire-safety-pccc-facility` (Windows) hoặc `~/.gemini/config/plugins/mfg-fire-safety-pccc-facility` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/mfg-fire-safety-pccc-facility/` vào `.agents/skills/mfg-fire-safety-pccc-facility` hoặc `.claude/skills/mfg-fire-safety-pccc-facility`.

### Cấu trúc tệp trong Repository
```text
mfg-fire-safety-pccc-facility/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/mfg-fire-safety-pccc-facility/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
