# НОША: lối chơi

## Luật

- Trọng lượng = 1 + số kỷ vật đang mang (từ 5 xuống 1).
- Bước lên ô có độ bền nhỏ hơn trọng lượng: băng vỡ, chơi lại màn. Nếu không, độ bền giảm đúng bằng trọng lượng.
- Độ bền chỉ thể hiện bằng vết nứt và màu băng. Ô ban đầu có 5 loại, từ dày (10) tới mỏng tang (2). Ô kề bên không chịu nổi bạn thì rung nhẹ và rỉ nước.
- Bỏ kỷ vật lúc nào cũng được, mất vĩnh viễn trong lượt chơi. Chơi lại màn thì trả về hành trang lúc vào màn.
- **Вехи (đề xuất thêm):** cọc đèn cắm trên băng. Phải thắp hết các cọc thì cửa sang bờ mới mở.

Lý do thêm вехи: nếu chỉ cần tới đích thì đường ngắn nhất không bao giờ bước lại ô nào, nên việc băng mòn dần không ảnh hưởng gì. Tôi đã thử 4381 ca giải được trên bản đồ ngẫu nhiên và không ca nào cần bước lại. Có cọc đèn thì phải vòng ra vòng vào, và mỗi bước mới thật sự có giá.

| Bỏ | Mất trong game |
|---|---|
| 1 Песня | Nhạc tắt, chỉ còn gió |
| 2 Краски | Thế giới thành đen trắng |
| 3 Фонарь | Tầm nhìn từ khoảng 3 ô còn 1 ô |
| 4 Письмо | Mất các đoạn thư và lý do về nhà |

## Điều khiển

- Đi: phím mũi tên, WASD, hoặc bấm vào ô kề.
- Bỏ kỷ vật: phím 1 đến 4 hoặc bấm biểu tượng, **bấm lần hai để xác nhận** (tránh lỡ tay).
- R: chơi lại màn. M: tắt tiếng. Nút RU/EN: đổi ngôn ngữ.

## 8 màn

Số bước ít nhất khi còn 4 / 3 / 2 / 1 / 0 kỷ vật. Solver đã xác nhận cả 8 màn giải được ở cả 5 mức.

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

Kết thúc tính theo số kỷ vật khi tới cửa: 4, 1 đến 3, hoặc 0.

## Trang itch.io

**Русский**

> **НОША** — короткая головоломка о том, что мы несём домой.
>
> Новогодняя ночь. На том берегу замёрзшего озера ещё горит окно. У тебя с собой песня, краски, фонарь и письмо от мамы. Чем больше несёшь, тем ты тяжелее, а лёд тонкий. Любую вещь можно отпустить. Вернуть нельзя.
>
> Отпустишь песню — стихнет музыка. Краски — мир станет чёрно-белым. Фонарь — темнота подойдёт ближе. Письмо — забудется, зачем идти.
>
> 8 переходов, 10–15 минут, 3 финала. Играется в браузере, лучше в наушниках.
>
> **Управление:** стрелки, WASD или клик по соседней льдине. 1–4 — отпустить вещь. R — начать переход заново.

**English**

> **НОША (Burden)** is a short puzzle game about what we carry home.
>
> New Year's Eve. Across a frozen lake, one window is still lit. You carry a song, your colours, a lantern and a letter from your mother. The more you carry, the heavier you are, and the ice is thin. You can let go of anything. You can't get it back.
>
> Let go of the song and the music stops. The colours, and the world turns black and white. The lantern, and the dark moves closer. The letter, and you forget why you are walking.
>
> 8 crossings, 10–15 minutes, 3 endings. Plays in the browser, best with headphones.
>
> **Controls:** arrows, WASD, or click a neighbouring tile. 1–4 to let go of an item. R to restart the crossing.

**Khai báo AI**

> **RU:** Игра сделана с помощью генеративного ИИ: код, тексты, а также графика и звук, которые создаёт этот код. Замысел, правила и финальные решения — автора. Чужих ассетов нет.
>
> **EN:** Made with the help of generative AI: the code, the writing, and the graphics and sound that the code generates. Concept, rules and final decisions are the author's. No third-party assets.
