# Làng Đồng Lúa — Bible series 2D thời bao cấp (10 tập × 15–20 phút — độ dài tập đổi từ 10–15 lên 15–20 phút theo lệnh user 03/12 ~23:39 "dựng kịch bản phim cho khoảng 10 tập mỗi tập 15-20p")
Ngày lập: 03/12/2026. User chốt 03/12 ~21:44: 10 tập, 1 ngôi làng quê duy nhất,
cùng làng + cùng nhân vật + cùng khung cảnh xuyên suốt.

## Tên làng (ĐỀ XUẤT — chờ user duyệt, có thể đổi)
**Làng Đồng Lúa** — làng quê hư cấu vùng đồng bằng Bắc Bộ, ven sông, cấy 2 vụ
lúa/năm, có hợp tác xã nông nghiệp. Tên gợi ruộng đồng, không trùng tên xã
thật nào mà team biết; nếu user muốn tên khác thì đổi trước khi dựng tập 1.

## Gia đình chính (sống trong làng, xuyên suốt 10 tập)
- **Bố — Nguyễn Văn Hòa, 35 tuổi**: xã viên đội sản xuất 2, HTX nông nghiệp
  làng Đồng Lúa. Vai rộng, da ngăm nắng, tay chai sần. Hiền lành, chịu khó,
  hay cười; thương con.
- **Mẹ — Trần Thị Lan, 33 tuổi**: làm đồng + lo việc nhà, nuôi lợn + vườn rau.
  Nhỏ nhắn, nhanh nhẹn, tháo vát; giọng dỗ con ấm.
- **Con — Nguyễn Văn Minh (Tí), 9 tuổi**: học lớp 3 trường làng. Hiếu động,
  tò mò, thương bố mẹ; hay chạy lon ton, hay hỏi.

## Nhân vật phụ xuyên suốt (xuất hiện theo tập)
- **Bà Sáu, ~65 tuổi**: nhân viên bán hàng cửa hàng mậu dịch xã — cân gạo,
  đóng dấu sổ. Nghiêm nhưng tốt bụng.
- **Ông Tư, ~60 tuổi**: đội trưởng đội sản xuất 2 — cầm kẻng điều công buổi
  sáng, giao việc cho xã viên.
- **Cô Hằng, ~25 tuổi**: cô giáo trường làng.
- **Chú Ba**: thợ sửa xe đạp đầu làng (xe đạp Thống Nhất cà tàng của cả làng
  đều qua tay chú).

## Địa điểm cố định (dùng lại xuyên suốt 10 tập — vẽ 1 lần, dùng nhiều lần)
1. **Đình làng + sân đình + cây đa + giếng làng**: trung tâm làng; họp dân,
   lễ hội, trẻ con chơi.
2. **Sân kho HTX**: sân gạch rộng, kho thóc, cân đĩa lớn, xe cải tiến, đống
   rơm; nơi tập trung điều công 7 giờ sáng (tiếng kẻng).
3. **Cửa hàng mậu dịch xã**: nhà ngói 3 gian, biển gỗ sơn chữ "CỬA HÀNG MẬU
   DỊCH", quầy gỗ dài, cân đĩa, sạp hàng, bao tải đay; sân đất trước cửa là
   chỗ xếp hàng (tập 1).
4. **Ngõ làng**: đường đất, tường đất + tre hai bên, cổng nhà gỗ, lũy tre.
5. **Trường làng**: nhà ngói 3 gian, sân đất, bảng đen, cột cờ.
6. **Nhà gia đình Hòa**: nhà ngói 3 gian (nhóm trung bình — xem research
   §5), sân gạch nhỏ, bếp + cối xay + chuồng lợn một bên, giếng + bể nước
   một bên, vườn rau sau nhà, bàn thờ gia tiên giữa nhà.

## Bảng màu (phong cách chung — trầm, ấm, đúng thời)
- Đất/nâu: tường đất #B89B72, đất đường #C9A67A; (mã màu đầy đủ từng nhân
  vật xem file characters.md).
- Nâu áo: #6B4A2F (nâu sờn), #7A5A38; chàm: #3E5A6B; xanh lá: #6B7A4A;
  vàng rơm: #D9B96A; da: #E9B98C / #F6D3A8 / #CE9668 (giữ như rig Gióng).
- TRÁNH: màu neon, màu quá tươi/sặc sỡ, đồ hiện đại.

## Quy tắc vẽ (bắt buộc — từ lệnh user + bài học Gióng v14)
- MỘT phong cách thống nhất cho mọi nhân vật + khung cảnh: flat 2D chi tiết
  kiểu họa sĩ phim chuyên nghiệp (3 lớp bề mặt: base gradient + texture +
  edge; mắt hạnh nhân 2 highlight; tay chân phân đoạn có khuỷu/gối).
- Nhân vật CHUYỂN ĐỘNG THẬT (đi, tay chân, chen hàng, nhích từng bước).
- KHÔNG boil giật: chỉ dùng boil nội suy mượt biên độ nhỏ (như rig v15:
  BOIL_U smoothstep, AMP_MULT 1.0, seed tĩnh cho độ dày nét); mọi chuyển
  động đổi trạng thái đều easing (smoothstep/eIO/eBack nhẹ); camera TĨNH
  trong clip test (không push-in/zoom khi nhân vật đang đi).
- Tự xem hết video mẫu + đo MAD trước khi giao; mắt user là chuẩn cuối.
- Chuẩn đẹp: bằng/hơn Đom Đóm Diệu Kỳ / Bách Quỷ Dân Gian (flat 2D đủ màu,
  nhân vật đầy thân người) — so từng khung với reference trước khi giao.

## Tập 1 (giữ nguyên): "Xếp hàng mua gạo bằng tem phiếu"
Xem storyboard.md. Ngày cửa hàng mậu dịch xã có gạo về — cả làng ra xếp
hàng từ tờ mờ sáng (xem research §3: xếp hàng dài ở nông thôn chỉ hợp lý
vào ngày phát gạo theo đợt).
