# Episodes — các tập phim

Mỗi tập là 1 thư mục `episodes/<id-tập>/` chứa:

- `segments.json` — danh sách các đoạn 30 giây của tập. Xem mẫu
  `sample-30s/segments.json`. Mỗi segment:
  - `id`: `seg-NN` (2 chữ số, theo thứ tự trong tập).
  - `status`: `ready` (đủ shot + audio, render được) hoặc `planned`
    (chưa đủ — workflow sẽ từ chối render).
  - `shots`: danh sách id shot trong `SHOT_MAP` của module
    `shots_module` (vd `render.shots_ep01`).
  - `audio`: danh sách file wav trong `audio/`, nối theo thứ tự để
    ghép vào đoạn. Lời kể render bằng giọng KCLS trên máy VM rồi
    commit vào đây (mỗi câu 1 file wav, < 1 MB).
  - `scene` / `scene_name`: cảnh trong kịch bản, để đối chiếu.
- `audio/` — file wav lời kể + thoại của tập (theo câu).

## Các tập hiện có

| Tập | Thời lượng | Đoạn | Trạng thái |
|---|---|---|---|
| `sample-30s` | 30 giây | 1 | `ready` — mẫu kiểm tra pipeline |
| `ep01-xep-hang-mua-gao-bang-tem-phieu` | ~19 phút | 38 | `planned` — chờ duyệt bảng nhân vật v6, chưa viết `shots_ep01`, chưa có audio |

Kịch bản 10 tập nằm trong `episodes/scripts/` (bản làm việc).
Bible làng + nhân vật: `docs/village-bible.md`, `docs/characters.md`.
