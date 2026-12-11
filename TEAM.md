# TEAM — Lab 25 Vision Agent

- **Tên nhóm:** Nhom1234 (khớp `group_name` trong `submission/group_info.json`)
- **Level/lớp:** L3B (ghi đúng mã level/lớp do coach công bố, áp dụng cả L3 và L4)
- **Link repo nhóm:** https://github.com/luongvh2510/K5-L3B-Track3-Day25-Nhom1234-VisionAgent

> Thông tin thành viên ở đây phải khớp `submission/group_info.json` và mục 0 của `submission/report.md` (họ tên, MSSV, vai trò).
> Repo là public: chỉ ghi họ tên và MSSV, **không** ghi số điện thoại, email, địa chỉ.

# Thành viên

| STT | Họ và tên | MSSV | Vai trò | Đóng góp chính |
|---|---|---|---|---|
| 1 | Nguyen Trong Nghia | 2A202603835 | Infra & Probe/Sweep Lead | Host Qwen3-VL-4B trên Colab T4 + ngrok; `probe.py` (`convert_with`, `infer_convention`), `sweep.py` (`find_sweet_spot`), `submission/converter.py`; chạy probe + sweep; report mục 0–3; kiểm tổng trước khi nộp |
| 2 | Vo Hong Luong | 2A202603839 | Core Pipeline & Stress/QA Lead | 13 ảnh BYOD + `gold.jsonl`; `geometry.py`, `enforce_consistency` (`pipeline.py`), `overlay.py`, `DEFENDED_SYSTEM_PROMPT` (`prompts.py`); chạy main, stress, overlays; report mục 4–8 |

Nhóm có 2 thành viên nên 4 vai trò mẫu được gộp thành 2: TV1 nhận Infra & Sweep cùng phần Probe/converter của Data & Probe Lead; TV2 nhận dataset và `geometry.py` của Data & Probe Lead cùng toàn bộ Core Pipeline và Stress Test & QA. Lượt gọi model chia theo thời gian: TV1 chạy probe/sweep rồi push `raw_traces.jsonl`, sau đó TV2 mới chạy main/stress, để hash chain không bị ghi song song.

# Cá nhân

INDIVIDUAL — mỗi thành viên tự khai đóng góp và điều đã học.

Mỗi thành viên sao chép mục mẫu bên dưới, đổi tiêu đề thành họ tên không dấu và MSSV của mình, rồi **tự** điền.

## NguyenTrongNghia-2A202603835

- Vai trò: TV1 — Infra & Probe/Sweep Lead.
- Phần đã làm (file / commit):
  - Dựng endpoint Qwen3-VL-4B-Instruct (4-bit) trên Colab T4 qua ngrok, token để trong Colab Secrets; chia URL/API key cho nhóm, `run_lab.py ping` trả `pong`.
  - `src/lab25/probe.py`: `convert_with`, `infer_convention`; `src/lab25/sweep.py`: `find_sweet_spot`; `submission/converter.py`: `to_standard_box` (commit `71e512d`).
  - Chạy probe → chọn `norm1000/xyxy` (mean IoU 0.9464) và điền converter; chạy sweep 4 mức, sweet spot 100352 (commit `4800333`).
  - Viết report mục 0–3, điền `group_info.json` và `TEAM.md`; kiểm tổng `submission/` trước khi nộp.
- Điều đã hiểu được: Box của VLM vô nghĩa nếu không biết model dùng thang đo và thứ tự trục nào. Phải đo bằng ảnh có gold rồi so 6 giả thuyết, không được đoán theo tài liệu. Ngân sách `max_pixels` quyết định số visual token (khoảng ×2 mỗi lần gấp đôi), nhưng token nhiều hơn không chắc cho box sát hơn: IoU cao nhất ở 200704, không phải ở 802816. Hash chain trong `raw_traces.jsonl` buộc cả nhóm phải gọi model lần lượt trên một máy.
- Khó khăn và cách xử lý: Converter phải điền theo kết quả đo, nhưng probe lại cần converter để tính IoU. Cách xử lý là viết sẵn logic quy đổi, để trống 2 hằng số; lần chạy probe đầu ghi `raw_box`, sau khi điền hằng số thì chạy lại. Khi commit, Git cảnh báo đổi CRLF sang LF trong `raw_traces.jsonl`; mình kiểm lại thì hash tính trên nội dung JSON chứ không trên ký tự xuống dòng, và chuỗi 10 trace vẫn đúng.

## HoVaTen-MSSV

- Vai trò:
- Phần đã làm (file / commit):
- Điều đã hiểu được:
- Khó khăn và cách xử lý:
