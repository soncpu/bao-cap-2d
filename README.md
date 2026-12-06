# Phim 2D — Thời Bao Cấp (làng Đồng Lúa)

Repo render video cho series phim 2D **thời bao cấp** — 10 tập × 15–20 phút,
một ngôi làng quê duy nhất (làng Đồng Lúa, đồng bằng Bắc Bộ), nhân vật và
khung cảnh xuyên suốt. **Một repo cho cả kênh/series**, không dùng chung
với repo nào khác.

> Trạng thái: pipeline đã dựng xong và kiểm tra được bằng mẫu 30 giây.
> Tập 1 chưa render được — đang chờ duyệt bảng nhân vật v6, chưa viết
> `render/shots_ep01.py`, chưa có audio lời kể. Xem `episodes/ep01-.../
> segments.json` (status `planned`).

## Cách hoạt động

1. **Mỗi tập chia thành các đoạn 30 giây** (`seg-01`, `seg-02`, …).
   Tập 19 phút ≈ 38 đoạn. Danh sách đoạn nằm trong
   `episodes/<tập>/segments.json`.
2. **GitHub Actions render song song**: workflow `render.yml` lập matrix
   từ `segments.json`, mỗi đoạn chạy 1 job riêng trên runner
   `ubuntu-latest` (miễn phí với repo public), rồi job `stitch` nối
   các đoạn lại bằng ffmpeg thành file mp4 hoàn chỉnh.
3. **Máy local không làm gì nặng**: chỉ render **lời kể** (giọng KCLS,
   chạy trên máy VM) rồi commit file wav vào `episodes/<tập>/audio/`.
   GitHub chỉ vẽ hình + ghép tiếng — không chạy TTS.

```
máy VM (local)                    GitHub Actions (cloud, miễn phí)
─────────────────                 ─────────────────────────────────
kịch bản → lời kể KCLS            plan: đọc segments.json → matrix
   → wav từng câu                   render-segment (song song):
   → commit vào audio/                 mỗi job vẽ 1 đoạn 30s
                                      (PIL + ffmpeg)
                                   stitch: nối các đoạn → mp4
                                      → artifact {tập}-final
```

## Cách chạy 1 tập

1. Mở tab **Actions** → workflow **"Render 2D episode (30s segments, parallel)"**
   → nút **Run workflow**.
2. Nhập:
   - **episode**: tên thư mục tập trong `episodes/`
     (vd: `sample-30s`, `ep01-xep-hang-mua-gao-bang-tem-phieu`).
   - **segments**: `all` (render toàn bộ tập) hoặc danh sách đoạn
     cần render lại, vd: `seg-05,seg-06`.
3. Chờ chạy xong. File hoàn chỉnh nằm ở trang của lần chạy đó, mục
   **Artifacts** → **`{episode}-final`** (vd: `ep01-...-final`),
   tải về là file `{episode}-final.mp4`. Artifact giữ 30 ngày.
4. Các đoạn lẻ cũng có artifact riêng (`seg-{episode}-seg-NN`, giữ 7 ngày)
   để kiểm tra từng đoạn khi cần.

Lần chạy đầu tiên nên thử với `sample-30s` (1 đoạn 30 giây, đã có sẵn
hình + audio) để kiểm tra pipeline trước khi render tập thật.

## Quy ước đặt tên

| Thứ | Quy ước | Ví dụ |
|---|---|---|
| Tập | thư mục `episodes/<id-tập>/` | `ep01-xep-hang-mua-gao-bang-tem-phieu` |
| Đoạn | `seg-NN` (2 chữ số, 30 giây/đoạn) | `seg-01` … `seg-38` |
| File đoạn | `{seg-NN}.mp4` trong artifact | `seg-05.mp4` |
| Artifact đoạn | `seg-{episode}-{seg-NN}` | `seg-ep01-...-seg-05` |
| File hoàn chỉnh | `{episode}-final.mp4` | `ep01-...-final.mp4` |
| Audio lời kể | `episodes/<tập>/audio/<câu>.wav` | `audio/l01.wav`, `audio/l02.wav`… |
| Module shot | `render/shots_<tập>.py`, biến `SHOT_MAP` | `render/shots_ep01.py` |

Mỗi đoạn trong `segments.json` có: `id`, `status` (`ready`/`planned`),
`shots` (danh sách id shot trong `SHOT_MAP`), `audio` (danh sách file
wav, nối theo thứ tự), `scene`/`scene_name` (để đối chiếu kịch bản).

## Thêm 1 tập mới

1. Tạo `episodes/<id-tập>/` với `segments.json` (xem mẫu
   `episodes/sample-30s/segments.json`) + thư mục `audio/`.
2. Viết `render/shots_<id-tập>.py`: mỗi shot là hàm `f(t) -> PIL Image`,
   `t` trong `[0, 1]`; khai báo `SHOT_MAP = {id: (fn, giây, tâm camera,
   (zoom đầu, zoom cuối))}`. Dùng lại nhân vật trong `render/characters.py`
   và bối cảnh cố định trong `docs/village-bible.md`.
3. Render lời kể bằng giọng KCLS trên máy VM, chia theo câu, đặt vào
   `episodes/<id-tập>/audio/`, khai báo trong từng segment.
4. Đổi `status` từng segment sang `ready` khi đủ shot + audio.
5. Chạy workflow với `episode=<id-tập>`.

## Giới hạn cần biết

- Runner miễn phí: 2 CPU, 7 GB RAM — đủ cho 1 đoạn 30s (720 khung hình).
  Đo thực tế trên máy local: 2 giây video render trong 10 giây
  (~0,2 giây/khung) → 1 đoạn 30s mất khoảng 3–5 phút kể cả cài đặt;
  38 đoạn chạy song song nên cả tập xong trong khoảng 10–15 phút
  (tính theo tường đồng hồ).
- File wav: mỗi file < 100 MB (giới hạn GitHub). Lời kể chia theo câu
  (mỗi câu vài giây, < 1 MB) nên không bao giờ chạm giới hạn này.
- Video xuất ra: 1080×1920 dọc, 24fps, H.264 + AAC. (Series bao cấp
  dựng dọc theo mẫu đã duyệt; nếu tập sau cần ngang 1920×1080 thì đổi
  `W, H` trong `render/palette.py` và `segments.json` của tập đó.)
- Workflow chỉ chạy khi bấm tay (`workflow_dispatch`) — không tự chạy
  khi push code, để tránh tốn lượt chạy vô ích.

## Cấu trúc repo

```
.github/workflows/render.yml   workflow render song song + noi
render/
  palette.py                   canvas, bang mau, font, chu, easing
  characters.py                ve nhan vat, dao cu (tu mau 30s da chung minh)
  shots_sample.py              6 shot mau A–F (phong cach video tham chieu)
  shots_ep01.py                (CHUA CO — viet sau khi duyet bang nhan vat v6)
  render_segment.py            CLI render 1 doan (video + ghep audio)
tools/
  plan_matrix.py               doc segments.json -> matrix cho workflow
  stitch.py                    noi cac doan mp4 thanh tap hoan chinh
episodes/
  sample-30s/                  mau 30s (1 doan, co san audio) — smoke test
  ep01-xep-hang-mua-gao-bang-tem-phieu/   tap 1 (38 doan, status planned)
  scripts/                     kich ban 10 tap (ban lam viec)
docs/
  village-bible.md             bible lang Dong Lua (nhan vat, dia diem)
  characters.md                mo ta nhan vat
  portraits-bc-v6.png          bang nhan vat v6 (CHO DUYET)
```

## Test local (không cần GitHub)

```bash
# Render 2 giay dau cua mau de kiem tra code chay duoc:
python3 -m render.render_segment \
  --spec episodes/sample-30s/segments.json --segment seg-01 \
  --out /tmp/test-seg-01.mp4 --seconds 2

# Render tron 30s mau:
python3 -m render.render_segment \
  --spec episodes/sample-30s/segments.json --segment seg-01 \
  --out /tmp/seg-01.mp4

# Kiem tra plan + stitch:
python3 tools/plan_matrix.py episodes/sample-30s/segments.json all
python3 tools/stitch.py episodes/sample-30s/segments.json out/ out/sample-30s-final.mp4
```
