# НОША: hình ảnh

Hồ băng 3D nhìn nghiêng từ trên cao, như một mô hình nhỏ trong đêm. **WebGL2 thuần, không dùng thư viện**, không có file ảnh: mọi thứ do code vẽ. Chữ dùng font serif có sẵn trong máy.

## Bảng màu

| Vai trò | Màu |
|---|---|
| Trời đêm | `#070B1A` → `#14274A` |
| Nước dưới băng | `#04101C` |
| Băng dày / băng mỏng | `#DCF1FF` / `#2E6A8C` |
| Tuyết | `#C9DAEE` |
| Cực quang | `#3BE8A0`, `#7A5CFF` |
| Đèn lồng, вехи, cửa sổ | `#FFB45A`, `#FFD27A` |
| Mũ, găng, khăn, len trên cọc (màu đỏ chỉ dành cho những thứ này) | `#D8342B` |

Lạnh là hồ, ấm là người và nhà. Bỏ Краски thì mọi màu rút hết, chỉ màu đỏ ở lại: mũ, găng, khăn, những sợi len trên cọc.

## Cảnh

- Lưới tảng băng, bờ tuyết, rừng thông, căn nhà sáng đèn ở xa. Mỗi màn căn nhà gần và to hơn.
- Nhân vật nhỏ, áo xanh, mũ đỏ, kỷ vật mang trên người nên bỏ món nào là thấy thiếu món đó. Càng nặng càng còng và bước càng chậm.
- Trời có sao và cực quang; cực quang phản chiếu xuống mặt băng.
- Đèn lồng là nguồn sáng ấm có bóng đổ. Ngoài tầm đèn, vết nứt chìm dưới lớp tuyết mờ.
- Cọc chưa thắp ánh xanh lạnh, thắp rồi thành vàng ấm. Mỗi cọc buộc một sợi len đỏ, đầu len chỉ về căn nhà.
- Người thứ hai trên bờ xa: đèn pin trắng lạnh ở màn 2 và 3, đèn vàng ấm từ màn 4 đến 7.
- Màn chữ mở đầu và kết thúc dùng góc máy thấp để thấy trọn bầu trời, rồi máy bay lên cao khi vào chơi.

## Model

Mọi model đều do code dựng lúc tải trang, bằng lớp `Geo` trong `index.html`. Cách làm học từ game bể cá (three.js) của tác giả, viết lại cho WebGL2 thuần:

| Kỹ thuật | Hàm | Dùng cho |
|---|---|---|
| Thân mềm từ hàm khoảng cách (SDF), lưới surface nets, pháp tuyến theo độ dốc | `sdf`, `robe`, `faceF` | Áo, mặt, tay, tóc, ba lô, ủng, dép |
| Khối bo cạnh để viền bắt sáng | `box` | Ván, khung cửa, thùng, hàng rào |
| Ống và dây đai chạy theo đường cong | `tube` | Gậy, quai ba lô, khăn, nơ len, dây đèn |
| Tiện tròn, giữ góc cứng, bẻ được vành | `lathe` | Đèn, kèn, cốc, gỗ tròn, gờ len của mũ |
| Tấm lưới tự tính pháp tuyến | `skin` | Tuyết mái nhà, rèm, khăn bàn, cành thông |
| Lông và len bằng chùm sợi nhỏ | `tufts`, `furry` | Cổ áo, gấu áo, quả bông |
| Bóng khe nướng sẵn vào từng đỉnh | `bake` | Tất cả, trừ mặt đất và băng |
| Chất liệu: vải, len đan, lông, gỗ, kim loại, da, men, lá, lửa, băng, da thuộc | `of(...)` và shader `obj` | Mọi vật rắn |

- **Rừng thông** vẽ bằng instancing: 3 mức chi tiết, mỗi mức 3 dáng cây, đung đưa theo gió. Cây ngoài khung hình bị bỏ qua.
- **Bóng trăng** của đất, rừng và nhà chỉ vẽ một lần mỗi màn; mỗi khung hình chỉ thêm bóng người, cọc và cánh cửa.
- **Hạt nhỏ** (vân gỗ, mũi len) tự tắt khi nhìn từ xa nên không bị lấp lánh nhiễu.
- **Mất Краски:** shader chỉ giữ màu ở những thứ vốn là len đỏ. Gỗ nâu dưới ánh đèn cũng thành xám.

Chi tiết phục vụ cốt truyện, đừng bỏ khi sửa model: tay trái để trần, dép vải rồi ủng dạ, nơ len trên cọc, một đầu khăn bị tháo len, chuông nhỏ trên cửa, bức tranh hồ và mũ đỏ trong phòng, bàn ba đĩa, một nửa dây đèn tắt ở màn 8.

## Vết nứt và băng vỡ

- Băng càng yếu càng trong, càng tối và càng nhiều nhánh nứt.
- Khi bước, vết nứt chạy ra từ bàn chân kèm một vệt sáng ngắn.
- Khi vỡ: ô tách thành mảnh, mảnh nghiêng và chìm, nước bắn, máy quay rung nhẹ.
- Kỷ vật bị bỏ chìm chậm dưới lớp băng, còn nhìn thấy mờ dần. Đèn lồng chìm vẫn hắt sáng lên qua băng một lúc lâu.

## Kỹ thuật lấy từ file tham khảo

File đó chạy three.js với WebGPU nên không dùng thẳng được. Tôi viết mới bằng GLSL cho WebGL2 theo cùng ý tưởng:

| Ý tưởng | Dùng trong НОША |
|---|---|
| Khúc xạ mặt nước từ ảnh chụp khung hình, tách màu nhẹ | Nhìn xuyên băng xuống nước và vật đang chìm |
| Nước hấp thụ ánh sáng theo độ sâu | Băng dày xanh sữa, băng mỏng đen |
| Vân Voronoi tạo một lần rồi dùng lại | Vết nứt và vân băng |
| Lưới dữ liệu cập nhật mỗi khung hình | Độ bền từng ô, chuyển mượt |
| Tuyết phủ có độ dày, hạt lấp lánh | Bờ tuyết, tuyết đọng trên băng |
| Bông tuyết tính trong vertex shader | Tuyết rơi gần như không tốn CPU |
| Kho hạt dùng lại | Mảnh băng, nước bắn, tàn lửa |
| Chuyển mượt giữa các bộ ánh sáng | Hiệu ứng mất màu, mất đèn |
| Tự hạ độ phân giải khi chậm | Giữ mượt trên máy yếu |

Không mang sang: mô phỏng hạt bằng compute shader (WebGL2 không có) và ánh sáng dội theo màn hình (quá nặng cho khung nhúng).

## Khung hình

Thiết kế cho 960×600, tự co giãn theo cửa sổ và toàn màn hình. Máy không có WebGL2 thì hiện thông báo bằng hai thứ tiếng.
