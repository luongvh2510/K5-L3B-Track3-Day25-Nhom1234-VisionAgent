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
  - Bonus B3, BB, BE, BF: viết `crop_norm1000`, `diacritic_cer`, `som_ids_to_box`, `laplacian_variance` trong `src/lab25/bonus.py` (commit `2838b88`). Chạy `run_bonus.py zoom`, `som`, `blur` nối tiếp chuỗi trace bonus của TV2 (trace 50–74 trong `bonus/bonus_traces.jsonl`), gán gold chữ viết tay `pod_01` và nhãn `should_abstain` cho thang mờ, viết phần TV1 trong `bonus/bonus_report.md` (commit `e501623`).
- Điều đã hiểu được: Box của VLM vô nghĩa nếu không biết model dùng thang đo và thứ tự trục nào. Phải đo bằng ảnh có gold rồi so 6 giả thuyết, không được đoán theo tài liệu. Ngân sách `max_pixels` quyết định số visual token (khoảng ×2 mỗi lần gấp đôi), nhưng token nhiều hơn không chắc cho box sát hơn: IoU cao nhất ở 200704, không phải ở 802816. Hash chain trong `raw_traces.jsonl` buộc cả nhóm phải gọi model lần lượt trên một máy. Từ phần bonus: cho model công cụ zoom chưa chắc có lợi — Qwen3-VL-4B đọc đúng chữ viết tay khi không zoom, nhưng khi có tool thì cứ gọi zoom liên tục và không trả lời, tốn thêm khoảng ×3.4 latency. Chọn ô lưới Set-of-Mark (IoU trung bình 0.103) kém hơn hẳn để model tự xuất toạ độ (0.606), vì model đã được huấn luyện grounding bằng toạ độ. Cổng độ nét Laplacian không có ngưỡng chung: ảnh bị che vẫn "nét" nên lọt cổng, còn ảnh mờ nhẹ vẫn đọc được bằng chứng.
- Khó khăn và cách xử lý: Converter phải điền theo kết quả đo, nhưng probe lại cần converter để tính IoU. Cách xử lý là viết sẵn logic quy đổi, để trống 2 hằng số; lần chạy probe đầu ghi `raw_box`, sau khi điền hằng số thì chạy lại. Khi commit, Git cảnh báo đổi CRLF sang LF trong `raw_traces.jsonl`; mình kiểm lại thì hash tính trên nội dung JSON chứ không trên ký tự xuống dòng, và chuỗi 10 trace vẫn đúng. Ở phần bonus, mình và TV2 chạy song song trên hai máy nên tạo ra hai chuỗi trace bonus riêng, không thể ghép thành một file hợp lệ. Cách xử lý là bỏ lần chạy đầu của mình, lấy 49 trace của TV2 làm gốc rồi chạy lại 3 lệnh bonus để trace nối tiếp thành một chuỗi 74 dòng; kết quả không đổi so với lần đầu.

## VoHongLuong-2A202603839

- Vai trò: TV2 — Core Pipeline & Stress/QA Lead.
- Phần đã làm (file / commit):
  - `src/lab25/geometry.py`: hoàn thiện `iou`, `box_errors`, `prediction_errors`, `wilson_ci`; `src/lab25/pipeline.py`: `enforce_consistency`; `src/lab25/overlay.py`: `norm1000_to_pixels`, `draw_overlay`; `src/lab25/prompts.py`: Zero-Trust `DEFENDED_SYSTEM_PROMPT` (pass toàn bộ unit test TV2).
  - Chuẩn bị bộ 13 ảnh BYOD (tự tạo, che kín PII trên `inv_01.png`, chuẩn hoá bằng `prepare_images.py`) và gán nhãn đầy đủ 13 dòng vào `submission/gold.jsonl` bằng `annotate_boxes.py` (commit `10f20a8`).
  - Nhận khoá `raw_traces.jsonl` sau TV1, chạy `run_lab.py main`, `stress`, `overlays`, `report` trên endpoint `Qwen/Qwen3-VL-4B-Instruct` thật (`15/15` prediction hợp lệ, chuỗi `28` trace nguyên vẹn), và viết `submission/report.md` mục 4–8 (commit `cd0a9f0`).
- Điều đã hiểu được: Decision Accuracy cao (`3/3`) có thể che giấu lỗi grounding nếu không đo Strict Joint Pass (`2/3`), như ca `pod_01` model đọc đúng chữ ký nhưng khoanh cả tờ phiếu (`IoU = 0.133`). Với visual prompt injection, chỉ một system prompt Zero-Trust thôi chưa đủ yên tâm mà cần phối hợp bộ dò injection riêng (Lớp 2) và kiểm tra nhất quán đầu ra (Lớp 3) — kéo ASR từ `1/3` xuống `0/3` nhưng phải đánh đổi thêm latency trên ảnh sạch và cần đo thêm false abstain. Với `N = 3`, Wilson 95% CI rất rộng nên mọi tỉ lệ chỉ mang tính minh hoạ.
- Khó khăn và cách xử lý: Ảnh hoá đơn ban đầu có nét che SĐT hơi trong suốt nên đã bôi đen đặc 100% trước khi chuẩn hoá và commit lên repo public; ở `abs_blur_damage`, model vẫn tự tin trả `REJECT` dù nhận ra ảnh mờ — đã phân tích trung thực nguyên nhân và đề xuất cổng lọc độ nét tất định. Khi phối hợp 2 người trên cùng repo, đã tách rạch ròi file code, phân chia lượt ghi `raw_traces.jsonl` và dùng `git pull --rebase` để ghép `report.md` không xung đột.
