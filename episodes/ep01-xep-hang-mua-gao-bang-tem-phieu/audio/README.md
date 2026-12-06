# Audio tập 1 — CHƯA CÓ

Lời kể + thoại tập 1 render bằng giọng KCLS (VieNeu-TTS, chạy trên máy VM),
chia theo câu, mỗi câu 1 file wav:

- Đặt tên theo thứ tự câu trong kịch bản: `l01.wav`, `l02.wav`, …
- Khai báo đúng danh sách file vào từng segment trong `segments.json`
  (mục `audio`, nối theo thứ tự).
- Mỗi file wav < 100 MB (thực tế mỗi câu chỉ vài trăm KB).

Quy trình: kịch bản (`episodes/scripts/ep01-...md`) → tách câu → render KCLS
trên VM (xem `render_narr.py` mẫu trong thư mục mẫu cũ) → copy wav vào đây
→ đổi segment sang `ready` khi đủ shot + audio.
