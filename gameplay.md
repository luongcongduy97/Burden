# НОША: lối chơi

## Luật

- Trọng lượng = 1 + số kỷ vật đang mang (từ 5 xuống 1).
- Bước lên ô có độ bền nhỏ hơn trọng lượng: băng vỡ, chơi lại màn. Nếu không, độ bền giảm đúng bằng trọng lượng.
- Độ bền chỉ thể hiện bằng vết nứt và màu băng. Ô ban đầu có 5 loại, từ dày (10) tới mỏng tang (2). Ô kề bên không chịu nổi bạn thì rung nhẹ và rỉ nước.
- Bỏ kỷ vật lúc nào cũng được, mất vĩnh viễn trong lượt chơi. Chơi lại màn thì trả về hành trang lúc vào màn.
- **Вехи:** cọc đèn cắm trên băng. Phải thắp hết các cọc thì lối sang bờ mới mở. Nhờ vậy người chơi phải vòng ra vòng vào trên cùng lớp băng, và mỗi bước mới thật sự có giá.
- Đảo tuyết giữa hồ chịu mọi sức nặng, bước lại bao nhiêu lần cũng được.
- Ngoài tầm đèn, vết nứt không hiện rõ. Cọc đã thắp soi sáng các ô quanh nó.
- Tiến trình tự lưu khi sang màn mới; màn hình đầu có nút «Продолжить».

| Bỏ | Mất trong game |
|---|---|
| 1 Песня | Nhạc tắt, chỉ còn gió (và có tiếng gọi trong gió) |
| 2 Краски | Thế giới thành đen trắng, chỉ màu đỏ ở lại. Nhạc mất quãng ba, nghe trống |
| 3 Фонарь | Chỉ thấy vết nứt trong 1 ô thay vì khoảng 3 ô, xung quanh tối lại. Nhạc mất bass và cello |
| 4 Письмо | Mất các đoạn thư và lý do về nhà. Giai điệu quên vài nốt |

## Điều khiển

- Đi: phím mũi tên, WASD, hoặc bấm vào ô kề.
- Bỏ kỷ vật: phím 1 đến 4 hoặc bấm biểu tượng, **bấm lần hai để xác nhận** (tránh lỡ tay).
- Enter hoặc phím cách: đi tiếp. R: chơi lại màn. Esc: thôi không bỏ. M: tắt tiếng. Nút RU/EN: đổi ngôn ngữ. Lần đầu mở, game theo ngôn ngữ trình duyệt (Nga, Ukraina, Belarus, Kazakh thì tiếng Nga, còn lại tiếng Anh); sau khi bấm nút thì nhớ lựa chọn đó.

## 8 màn

Số bước ít nhất khi còn 4 / 3 / 2 / 1 / 0 kỷ vật. Hàm `checkLevels()` trong `index.html` xác nhận cả 8 màn giải được ở cả 5 mức (gõ vào console của trình duyệt để chạy lại).

| # | Tên | Cỡ | Вехи | Số bước | Ý chính |
|---|---|---|---|---|---|
| 1 | Берег / The Shore | 6×3 | 0 | 10/8/8/8/8 | Học đi, thấy lối tắt quá mỏng |
| 2 | Первая веха / First Waymark | 6×4 | 1 | 14/12/12/12/12 | Ngõ cụt: vào rồi phải ra trên cùng lớp băng |
| 3 | Короткий путь / The Short Way | 6×4 | 1 | 12/8/8/8/8 | Cám dỗ đầu tiên: bỏ một thứ là đi thẳng |
| 4 | Полынья / Open Water | 6×5 | 2 | 17/11/9/9/9 | Nhẹ đi thì đường ngắn gần một nửa |
| 5 | Рыбацкие лунки / Fishing Holes | 7×5 | 3 | 20/16/16/16/16 | Thứ tự thắp đèn quyết định tất cả |
| 6 | Остров / The Island | 7×5 | 3 | 18/16/14/12/12 | Đất liền ở giữa, đi ra ba nhánh; mỗi món bỏ đi lại ngắn hơn |
| 7 | Где тонко / Where It's Thin | 8×6 | 3 | 22/20/20/16/16 | Tên lấy từ câu tục ngữ «где тонко, там и рвётся» |
| 8 | Огни на том берегу / Lights Across the Water | 8×6 | 4 | 22/22/22/18/16 | Căn nhà ngay trước mặt, lối tắt chỉ mở khi đã bỏ gần hết |

**Màn 9. Своя ноша / One's Own.** Không phải câu đố và không thể thua, nên `checkLevels()` không tính màn này. Bản đồ nằm ở `LAST`. Phím 1 đến 4 lúc này là *trao*, cũng bấm hai lần, mở lần lượt; mỗi món trao thì được lại gần thêm một ô. Đường về không làm mòn băng. Enter hoặc bấm màn hình bỏ qua cảnh nghỉ cuối màn 8 và hiện nhanh chữ ở kết thúc. Chi tiết trong `story-v2.md` (lộ twist).

Kết thúc tính theo số kỷ vật còn giữ khi xong màn 8: 4, 1 đến 3, hoặc 0.

## Trang itch.io

**Русский**

> **НОША** — короткая головоломка о том, что мы несём домой.
>
> Новогодняя ночь. На том берегу замёрзшего озера ещё горит окно. У тебя с собой песня, краски, фонарь и письмо с подписью «Мама». Чем больше несёшь, тем ты тяжелее, а лёд тонкий. Любую вещь можно отпустить. Вернуть нельзя.
>
> Отпустишь песню — стихнет музыка. Краски — из всех цветов останется один. Фонарь — темнота подойдёт ближе. Письмо — забудется, зачем идти.
>
> 8 переходов, 10–15 минут, 3 финала. Играется в браузере, лучше в наушниках. Прогресс сохраняется. Есть английский язык.
>
> **Управление:** стрелки, WASD или клик по соседней льдине. 1–4 — отпустить вещь. R — начать переход заново.

**English**

> **НОША (Burden)** is a short puzzle game about what we carry home.
>
> New Year's Eve. Across a frozen lake, one window is still lit. You carry a song, your colours, a lantern and a letter signed “Mama”. The more you carry, the heavier you are, and the ice is thin. You can let go of anything. You can't get it back.
>
> Let go of the song and the music stops. The colours, and only one of them stays. The lantern, and the dark moves closer. The letter, and you forget why you are walking.
>
> 8 crossings, 10–15 minutes, 3 endings. Plays in the browser, best with headphones. Progress is saved. The game is in Russian and English.
>
> **Controls:** arrows, WASD, or click a neighbouring tile. 1–4 to let go of an item. R to restart the crossing.

**Khai báo AI**

> **RU:** Игра сделана с помощью генеративного ИИ: код, тексты, а также графика и звук, которые создаёт этот код. Замысел, правила и финальные решения — автора. Чужих ассетов нет.
>
> **EN:** Made with the help of generative AI: the code, the writing, and the graphics and sound that the code generates. Concept, rules and final decisions are the author's. No third-party assets.
