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

Lạnh là hồ, ấm là người và nhà. Bỏ Краски thì màu loang ra nước quanh hộp màu, rồi một vòng xám lan từ đúng chỗ đó ra cả thế giới, chỉ màu đỏ ở lại: mũ, găng, khăn, những sợi len trên cọc.

## Cảnh

- Lưới tảng băng, bờ tuyết, rừng thông, căn nhà sáng đèn ở xa. Mỗi màn căn nhà gần và to hơn.
- Nhân vật nhỏ, áo xanh, mũ đỏ, kỷ vật mang trên người nên bỏ món nào là thấy thiếu món đó. Càng nặng càng còng và bước càng chậm.
- Trời có cực quang dạng dải lụa, sao nhiều cỡ, đồi rừng xa, thỉnh thoảng có sao băng. Cực quang hắt màu xuống tuyết và soi xuống nước, băng.
- Nhà, cây, cọc đèn và người đều soi bóng dưới nước.
- Cửa sổ nhà hắt hình khung chữ thập lên tuyết trước hiên.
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
- **Bóng trăng** của đất, rừng và nhà chỉ vẽ một lần mỗi màn; mỗi khung hình chỉ thêm bóng người, cọc và cánh cửa. Bóng sắc ở chân vật và mềm dần khi đổ xa.
- **Hạt nhỏ** (vân gỗ, mũi len) tự tắt khi nhìn từ xa nên không bị lấp lánh nhiễu.
- **Mất Краски:** `lostAt` tính vòng xám đã lan tới đâu; sau vòng đó shader chỉ giữ màu ở những thứ vốn là len đỏ. Gỗ nâu dưới ánh đèn cũng thành xám.

Chi tiết phục vụ cốt truyện, đừng bỏ khi sửa model: tay trái để trần, dép vải rồi ủng dạ, nơ len trên cọc, một đầu khăn bị tháo len, chuông nhỏ trên cửa, bức tranh hồ và mũ đỏ trong phòng, bàn ba đĩa, một nửa dây đèn tắt ở màn 8.

## Băng và nước

- Băng càng yếu càng trong, càng tối và càng nhiều nhánh nứt. Mỗi vết nứt là một vách băng trắng cắm xuống lòng tảng, nhìn nghiêng thấy cả chiều sâu. Trong băng có bọt khí đông thành từng đĩa trắng xếp chồng.
- Khi bước, vết nứt chạy ra từ bàn chân kèm một vệt sáng ngắn.
- Mặt nước là lưới có sóng thật. Quanh mép băng và bờ có băng vụn; chỗ nào vỡ thì để lại bọt và mảnh vụn trôi theo gió.
- Hơi lạnh bốc là là trên mặt nước, tránh xa người chơi để không che vết nứt.
- Khi vỡ: chín mảnh, mỗi mảnh là một bè nhỏ tự lật, dập dềnh rồi chìm. Nước bắn thành vành, có cột nước, bụi nước, bọt khí, sóng xô các tảng bên cạnh.
- Kỷ vật bị bỏ chìm chậm dưới lớp băng, còn nhìn thấy mờ dần. Đèn lồng chìm vẫn hắt sáng lên qua băng một lúc lâu.

## Vật lý

| Vật | Cách tính | Hàm |
|---|---|---|
| Tảng băng | Lò xo có giảm chấn: nổi theo đúng sóng đang vẽ, nghiêng theo chỗ đặt chân, bị đẩy khi bước, chạm nhau thì đổi vận tốc | `step`, `bump`, `surfAt` |
| Đèn lồng, đèn trên cọc | Con lắc trên móc chuyển động, tính 120 bước mỗi giây | `hang`, `lantM` |
| Đuôi khăn | Dây 8 điểm (Verlet), có gió, không xuyên qua áo | `Tail`, `Strap` |
| Thân người | Lò xo cho gấu áo, quả bông, ba lô, thân mình, cú nhún khi đáp | `bodyStep` |
| Gió | Hướng đổi chậm, mạnh yếu theo cơn; cây, tuyết, khăn, khói, bọt nước dùng chung | `weather` |
| Bọt nước, băng vụn | Lưới 128×96, trôi theo dòng, tan dần | `foamStep`, `froth` |
| Dấu chân | Bản đồ 1024×768, ủng in tới đâu ghi tới đó, xoá khi chơi lại màn | `stride`, `tread` |

Vật lý chỉ để nhìn. Luật chơi (độ bền, trọng lượng, đường đi) vẫn tính trên ô như cũ.

## Diễn hoạt

- Chân trước nhấc và vươn, chân sau đạp mũi. Hông, vai, tay xoay ngược nhau. Đáp nặng thì người nhún và vài giọt nước bắn ở mép băng.
- Đầu nhìn về ô định bước, về cọc chưa thắp, hoặc về người trên bờ.
- Thắp cọc: loé sáng, tàn lửa, đèn đung đưa, một vòng sáng chạy ra theo viền các tảng băng.
- Bỏ đồ: Песня có vòng sóng theo nhịp nốt nhạc tắt dần, Краски loang màu, Фонарь bốc hơi, Письмо loang mực.
- Chuyển màn: khung hình đóng băng và nứt từ ngoài vào. Sau khi rơi xuống nước, ống kính còn đọng giọt. Mất càng nhiều đồ, sương giá càng lấn vào góc hình.
- Máy quay là lò xo mềm, theo nhẹ người chơi và con trỏ chuột. Máy nào bật giảm chuyển động thì tắt rung, tắt trôi.
- Pháo hoa có vệt bay lên và bốn kiểu nở, loé sáng xuống tuyết.

## Kỹ thuật lấy từ file tham khảo

File đó chạy three.js với WebGPU nên không dùng thẳng được. Tôi viết mới bằng GLSL cho WebGL2 theo cùng ý tưởng:

| Trong game bể cá | Dùng trong НОША |
|---|---|
| Sóng dùng chung công thức giữa shader và CPU | Tảng băng nổi đúng trên mặt nước đang thấy |
| Lưới bọt nước trôi theo dòng chảy | Bọt và băng vụn quanh chỗ vỡ |
| Khúc xạ từ ảnh chụp khung hình, tách màu nhẹ | Nhìn xuyên băng xuống nước và vật đang chìm |
| Nước hấp thụ ánh sáng theo độ sâu | Băng dày xanh sữa, băng mỏng đen |
| Che khuất và ánh sáng dội theo màn hình, mẫu 4×4 rồi làm mờ hai lượt | Khe tối giữa các tảng, ánh đèn hắt lên áo |
| Bóng mềm theo khoảng cách | Bóng trăng của cây, người, cọc |
| Tia sáng và hạt lơ lửng trong nước | Quầng đèn trong sương, luồng đèn pin có bụi tuyết |
| Ngọn lửa của cá dung nham | Ngọn lửa trong từng chiếc đèn |
| Bông tuyết rơi zíc-zắc, có sao sáu cánh, mờ theo tiêu cự | Tuyết rơi, sáng lên khi bay qua đèn |
| Kho hạt dùng lại, giọt nước kéo dài theo vận tốc | Tám loại hạt: tàn lửa, vụn băng, nước, hơi, lấp lánh, tuyết, màu, bọt khí |
| Đuôi khăn của người tuyết, thân cá uốn | Gấu áo, quả bông, sợi len trên cọc |
| Giọt nước trên ống kính khi trồi lên | Sau khi rơi xuống hồ |
| Tinh thể tuyết loé theo góc nhìn | Bờ tuyết và tuyết trên băng |
| Nút bấm bật lò xo, thẻ kính mờ | Túi đồ và các nút |
| Tự hạ chất lượng khi chậm, làm nét ảnh | Bốn mức, xem bên dưới |

## Thứ tự vẽ một khung hình

Trời (mỗi khung một phần sáu) → bóng trăng → cảnh lật ngược cho phản chiếu → vật dưới nước → cảnh chính → che khuất, quầng sáng, sương → loé sáng → xoá phông → chỉnh màu, sương giá, giọt nước.

Máy chậm thì `governor` tự hạ dần: 100%, 82%, 66%, 50% độ phân giải. Từ mức ba bỏ xoá phông và sương trên nước, mức bốn bỏ cả che khuất. Thêm `?q=full` vào địa chỉ để giữ mức cao nhất.

## Khung hình

Thiết kế cho 960×600, tự co giãn theo cửa sổ và toàn màn hình. Máy không có WebGL2 thì hiện thông báo bằng hai thứ tiếng.
