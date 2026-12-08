# 🐺 Làng Xí Nghiệp Nợ — Bảng điều khiển Quản trò Ma Sói

Ứng dụng web giúp Quản trò dẫn ván **Ma Sói** (luật Ultimate Werewolf kết hợp luật riêng của nhóm). App lo phần chọn người chơi, xếp chỗ ngồi quanh bàn và thiết lập bộ bài. Trong ván, app **chia bài**, gọi vai từng đêm, tự xử lý luật sống/chết và ghi lại toàn bộ ván đấu.

Có **hai cách chơi**:

- **Offline:** chỉ cần một máy của Quản trò, mở file `index.html` là chơi. Không cần cài đặt, không cần tài khoản.
- **Online:** mỗi người chơi dùng điện thoại riêng (`play.html`) để xem lá bài, chọn mục tiêu ban đêm và chat. Máy Quản trò điều khiển cả ván qua một server nhỏ.

<p align="center">
  <img src="docs/screenshots/03-dem-vong-lang.png" width="19%" alt="Quản trò gọi vai trên vòng làng">
  <img src="docs/screenshots/11-tien-tri.png" width="19%" alt="Kết quả soi của Tiên Tri">
  <img src="docs/screenshots/10-nguoi-choi-ban-dem.png" width="19%" alt="Người chơi chọn mục tiêu trên điện thoại">
  <img src="docs/screenshots/09-nguoi-choi-la-bai.png" width="19%" alt="Lá bài trên điện thoại người chơi">
  <img src="docs/screenshots/05-thao-luan.png" width="19%" alt="Đồng hồ thảo luận ban ngày">
</p>

## 📑 Mục lục

- [Tính năng chính](#-tính-năng-chính)
  - [Chuẩn bị ván](#1-chuẩn-bị-ván)
  - [Chơi online bằng điện thoại](#2-chơi-online-bằng-điện-thoại)
  - [Ban đêm](#3-ban-đêm)
  - [Báo cáo đêm và ban ngày](#4-báo-cáo-đêm-và-ban-ngày)
  - [Người chơi đã chết](#5-người-chơi-đã-chết)
  - [Dễ đọc, dễ bấm](#6-dễ-đọc-dễ-bấm)
- [Bắt đầu sử dụng](#-bắt-đầu-sử-dụng)
- [Danh sách vai](#-danh-sách-vai)
- [Tuỳ chỉnh cho nhóm của bạn](#️-tuỳ-chỉnh-cho-nhóm-của-bạn)
- [Lưu ý](#️-lưu-ý)
- [Kiểm thử tự động](#-kiểm-thử-tự-động)
- [Miễn trừ trách nhiệm](#-miễn-trừ-trách-nhiệm)
- [Công nghệ](#-công-nghệ)
- [Giấy phép](#-giấy-phép)

---

## ✨ Tính năng chính

### 1. Chuẩn bị ván

<p align="center">
  <img src="docs/screenshots/01-trang-dau.png" width="30%" alt="Trang đầu: số người chơi và chỗ ngồi">
  <img src="docs/screenshots/02-bo-bai.png" width="30%" alt="Thiết lập bộ bài">
  <img src="docs/screenshots/14-chia-bai.png" width="30%" alt="Chia bài bằng app">
</p>

- **Trang đầu:** chọn số người chơi, tick tên những người tham gia và **xếp chỗ ngồi** đúng vị trí quanh bàn. Muốn đổi chỗ thì chạm lần lượt 2 người, hai ghế tự đổi cho nhau.
- **Thiết lập bộ bài:**
  - **60 vai** chia 3 phe, mỗi vai có biểu tượng màu riêng, mô tả chức năng và điểm cân bằng.
  - Thanh **cân bằng** cho biết bộ bài đang nghiêng về phe nào.
  - Ô **Tìm vai…** gõ không dấu cũng được: gõ "tham phan" ra Thẩm Phán Nói Lắp.
  - Nút **Bắt đầu Đêm 1** nói rõ lý do khi chưa bấm được, ví dụ *"Thiếu 1 lá để bắt đầu"* hay *"Thừa 2 lá — bớt 2 lá để bắt đầu"*. Có Kẻ Trộm thì app tự tính thêm 2 lá dư.
  - **Lưu bộ bài** thường dùng thành mẫu có tên. **Chia sẻ bộ bài** cho Quản trò khác bằng link hoặc mã QR.
- **Nút Ngẫu nhiên** tạo một bộ bài cân bằng, đúng số người chơi:
  - Gồm lá phe Dân Làng, lá phe Sói và **0 hoặc 1 lá Phe Thứ 3**.
  - **Tổng điểm cân bằng luôn là -1, 0 hoặc +1.**
  - Tự giữ đúng các ràng buộc giữa vai:
    - có Kẻ Si Tình hoặc Tiên Tri Tập Sự thì luôn có **Tiên Tri thường**;
    - bầy Sói luôn có ít nhất 1 con cắn được mỗi đêm;
    - Sói không bao giờ chiếm từ một nửa làng trở lên;
    - Sinh Đôi luôn đủ cặp;
    - không bốc Kẻ Trộm.
  - Bấm thêm lần nữa để ra bộ khác. App ưu tiên những vai chưa ra ở mấy lần trước.
- **Hai cách chia bài:**
  - **Chia bài vật lý:** dùng lá bài thật như bình thường. Đêm 1, Quản trò gọi từng vai dậy để ghi tên.
  - **Chia bài bằng app:** app tự xáo và chia.
    - **Offline:** mỗi người chạm vào tên mình để xem rồi úp lại.
    - **Online:** lá bài gửi thẳng tới điện thoại từng người.
    - Màn chia bài cho biết ai **đã xem / chưa xem**. Người chưa xem thì bấm chuông để nhắc, hoặc tự đánh dấu là đã xem.

### 2. Chơi online bằng điện thoại

<p align="center">
  <img src="docs/screenshots/07-phong-online.png" width="30%" alt="Phòng chơi online của Quản trò">
  <img src="docs/screenshots/08-nguoi-choi-vao-phong.png" width="30%" alt="Người chơi vào phòng">
  <img src="docs/screenshots/09-nguoi-choi-la-bai.png" width="30%" alt="Lá bài của người chơi">
</p>

- **Quản trò tạo phòng:** có **mã phòng 5 chữ**, link, **mã QR** và nút chia sẻ qua Zalo, Messenger. Danh sách người chơi cho biết ai đang trực tuyến, ai mất kết nối.
- **Người chơi vào phòng:** mở link hoặc quét QR, gõ tên, chọn ảnh đại diện nếu thích. Người không chơi có thể vào **xem như khán giả**.
- **Lá bài trên điện thoại:**
  - Lá đến sẽ úp, người chơi tự lật xem.
  - Lá ghi rõ phe, chức năng, khi nào thức dậy và thắng khi nào.
  - Bấm **"Tôi đã nhớ vai trò"** để úp lại. Muốn xem lại thì bấm **Hiện**.
- **Chat:** kênh chung của làng, kênh riêng với Quản trò, kênh bầy Sói, kênh Cặp Đôi và phòng người chết. Quản trò có chế độ chậm, ghim tin và chuyển quyền.
- **Đổi máy Quản trò giữa chừng:** chuyển quyền sang máy khác, ván vẫn chơi tiếp.

👉 Hướng dẫn cài đặt chơi online: **[HUONG-DAN-ONLINE.md](HUONG-DAN-ONLINE.md)**.

### 3. Ban đêm

<p align="center">
  <img src="docs/screenshots/03-dem-vong-lang.png" width="30%" alt="Quản trò gọi Bảo Vệ trên vòng làng">
  <img src="docs/screenshots/10-nguoi-choi-ban-dem.png" width="30%" alt="Bảo Vệ chọn người trên điện thoại">
  <img src="docs/screenshots/11-tien-tri.png" width="30%" alt="Kết quả soi của Tiên Tri">
</p>

- **Gọi vai đúng thứ tự.** Thanh trên cùng ghi *Đêm 1 · Bước 2/5* và có từng ô cho từng bước. Quay lại bước trước bất cứ lúc nào.
- **Vòng làng:**
  - Người giữ vai đang được gọi sáng **viền theo phe**: xanh lá là Dân, đỏ là Sói, vàng là Phe Thứ 3.
  - Chạm vào mặt người chơi để chọn mục tiêu. Có mũi tên từ người giữ vai tới mục tiêu.
  - Tiêu đề vòng làng luôn cho biết còn bao nhiêu người sống, ví dụ *Vòng làng · 7 còn sống*.
- **Online:** người giữ vai tự chọn trên điện thoại, bấm **Xác nhận** là lựa chọn bay về máy Quản trò.
  - Bầy Sói thấy đề xuất của nhau ngay lập tức. App chỉ chốt khi **cả bầy chọn cùng một người**.
  - Người đang ngủ chỉ thấy *"… đang chọn, vui lòng chờ"*.
- **Kết quả soi luôn được úp.** Chạm để phóng to, chạm đúng vào lá thì lá mới lật. Quản trò lỡ chạm nhầm người thì vẫn chọn lại được mà không lộ kết quả.
  - **Tiên Tri:** mặc định chỉ có 2 kết quả, **👍 Là Sói** hoặc **👎 Không phải Sói**. Muốn dùng lá "A HOẶC B" như bản gốc (cho Người Sói, Người Hoá Sói, Phe Thứ 3) thì bật trong **Admin Actions**.
- **App tự tìm người ngồi cạnh** cho Chất Nhầy, Ma Cà Rồng Thân Thiện, Thám Tử, Mất Ngủ, Kẻ Đánh Bom, Con Cáo, Người Điều Khiển Gấu. Ván không xếp chỗ thì Quản trò tự chọn.
- **Con Ma** dậy mỗi đêm và viết 1 chữ cái. Các chữ đã viết hiện ở màn Thảo luận.

### 4. Báo cáo đêm và ban ngày

<p align="center">
  <img src="docs/screenshots/04-bao-cao-dem.png" width="30%" alt="Báo cáo đêm">
  <img src="docs/screenshots/05-thao-luan.png" width="30%" alt="Thảo luận">
  <img src="docs/screenshots/06-bieu-quyet.png" width="30%" alt="Biểu quyết treo cổ">
</p>

- **Báo cáo đêm** có hiệu ứng trời sáng và lật thẻ người chết.
  - Nguyên nhân tử vong được che mờ, chỉ Quản trò chạm vào mới xem.
  - Người đã chết mang nhãn thời điểm chết: **Đ1** là Đêm 1, **N2** là Ngày 2.
- **Thảo luận và Biện minh:** đồng hồ nằm ngay giữa vòng làng, có vòng đếm ngược (chuyển đỏ khi còn 30 giây). Có nút **−1:00 · −10s · +10s · +1:00** và nút *Kết thúc thảo luận ngay*.
- **Biểu quyết:** chạm vào ghế để chọn người bị treo cổ, hoặc bấm **Đi ngủ** nếu làng không treo ai. Khi chơi online, người chơi đề cử bí mật trên điện thoại.
- **Tự xử lý luật:** app tự lo các luật như
  - Cặp Đôi, Mẹ Trẻ, Sói Tuyết, Thợ Săn, Người Hầu Tận Tụy;
  - Frankenstein, Nhân Bản thừa hưởng vai;
  - Sói Con, Sói Đầu Đàn, Sói Trùm, Người Bệnh, Kẻ Bị Nguyền, Phù Thủy Già, Hoàng Tử, Già Làng…

  App cũng tự **kiểm tra thắng thua**, kể cả các phe Thứ 3.
- **Nhật ký sự kiện, dòng thời gian và xuất PDF** tổng hợp cả ván.

### 5. Người chơi đã chết

<p align="center">
  <img src="docs/screenshots/12-nguoi-choi-da-chet.png" width="30%" alt="Vai và nhật ký cho người đã chết">
</p>

- Người chơi online đã chết được xem **vai của mọi người**, **nhật ký các đêm và ngày trước** và **đêm nay đang diễn ra** (mũi tên ngay trên vòng làng).
- Họ vào **phòng chat người chết** và có thể **đoán phe thắng**. Hết ván, app cho biết ai đoán đúng.
- **Ngoại lệ: Con Ma.** Con Ma dù đã chết vẫn đang chơi cho phe Dân, nên **không** thấy vai, nhật ký hay phòng chat người chết.
- Khán giả chỉ thấy vai nếu Quản trò bật cho phép.

### 6. Dễ đọc, dễ bấm

<p align="center">
  <img src="docs/screenshots/13-co-chu-va-luat.png" width="30%" alt="Cỡ chữ và sổ tay Luật & vai">
</p>

- **Cỡ chữ Vừa / Lớn / Rất lớn.** Quản trò chỉnh trong Admin Actions, người chơi chỉnh trong **Luật & vai**. App nhớ cỡ chữ cho lần sau.
- App **không cho phóng to bằng hai ngón**, kể cả khi đang gõ chữ, để màn hình không bị nhảy giữa ván. Muốn chữ to hơn thì dùng cỡ chữ ở trên.
- **Sổ tay Luật & vai** cho người chơi: tra mọi vai trong ván (gõ không dấu cũng được) và đọc luật chơi.
- **Nút bấm đủ to** (ít nhất 44 px), chữ đủ tương phản để đọc trong phòng tối.
- Chơi được bằng **bàn phím** (Tab + Enter) và **VoiceOver**: các nút, ô nhập và ghế trên vòng làng đều có tên.
- Biểu tượng nút dùng một bộ icon thống nhất. Emoji chỉ còn trong chat, nhật ký và thông báo.

---

## 🚀 Bắt đầu sử dụng

**Offline: mở trực tiếp**

- Qua web (GitHub Pages): **https://hieukhongbietcode.github.io/lang-xi-nghiep-no/**
- Hoặc tải file [`index.html`](index.html) về rồi mở bằng trình duyệt (Chrome, Safari, Edge…).

**Online: người chơi dùng điện thoại riêng**

1. Quản trò mở app, bấm **Chơi online — tạo phòng**.
2. Người chơi quét mã QR hoặc mở link `…/play.html?room=MÃPHÒNG`.
3. Lần đầu cài server thì làm theo **[HUONG-DAN-ONLINE.md](HUONG-DAN-ONLINE.md)**.

> 💡 Trên điện thoại / iPad: mở link rồi chọn **Thêm vào Màn hình chính** để dùng như một ứng dụng riêng.

Hướng dẫn từng bước cho Quản trò: **[HUONG-DAN-SU-DUNG.md](HUONG-DAN-SU-DUNG.md)**.

---

## 🃏 Danh sách vai

<p align="center">
  <img src="docs/screenshots/vai-icons.png" width="90%" alt="Biểu tượng của 60 vai, chia theo phe">
</p>

**Phe Dân Làng (38 vai):** Bảo Vệ, Con Cáo, Con Ma, Dân Làng, Diễn Viên, Đứa Trẻ Hoang Dã, Frankenstein, Già Làng, Hiệp Sĩ Rỉ Sét, Hoàng Tử, Kẻ Bị Nguyền, Kẻ Đánh Bom, Kẻ Phóng Hỏa, Kẻ Si Tình, Ma Cà Rồng Thân Thiện, Mất Ngủ, Mẹ Trẻ, Người Bệnh, Người Cứng Cỏi, Người Điều Khiển Gấu, Người Hầu Tận Tụy, Người Hoá Sói, Người Khám Phá, Người Phù Phép, Nhà Tinh Thần Học, Nữ Thợ Săn, Phù Thủy, Phù Thủy Già, Sinh Đôi, Thám Tử, Thẩm Phán Nói Lắp, Thầy Tu, Thị Trưởng, Thợ Săn, Tiên Tri, Tiên Tri Bí Ẩn, Tiên Tri Hào Quang, Tiên Tri Tập Sự

**Phe Sói (11 vai):** Ma Sói, Nanh Sói, Người Sói, Pháp Sư Sói, Sói Ăn Chay, Sói Chiêm Bao, Sói Con, Sói Đầu Đàn, Sói Thiếu Niên, Sói Trùm, Sói Tuyết

**Phe Thứ 3 (11 vai):** Chất Nhầy, Chó Sói, Cupid, Du Côn, Kẻ Trộm, Nhân Bản, Sói Trắng, Thằng Ngốc, Thiên Thần, Trưởng Giáo Phái, Xác Sống

> Chạm vào tên hoặc biểu tượng của vai (ở màn Thiết lập bộ bài, hoặc nút **i** khi chơi) để xem mô tả chi tiết và điểm cân bằng.
>
> Quản trò còn tự tạo được **vai mới** (nút **Vai tự tạo** ở cuối Phe Thứ 3). Vai tự tạo đi kèm khi chia sẻ bộ bài.

---

## 🛠️ Tuỳ chỉnh cho nhóm của bạn

Mọi thứ nằm trong file `index.html` (mở bằng trình soạn thảo văn bản bất kỳ):

| Muốn thay đổi | Tìm trong file |
|---|---|
| Địa chỉ server chơi online | `const WS_SERVER = 'wss://…'` (sửa cả trong `play.html`) |
| Danh sách người chơi có sẵn | `const OFFICE_MEMBERS = [...]` |
| Ảnh đại diện theo tên | `const STAFF_AVATARS = { ... }`. Ai không có ảnh sẽ dùng avatar 2 chữ cái đầu |
| Vai, mô tả, thứ tự gọi | `const ROLES_DB = [...]` |
| Điểm cân bằng của vai | `const ROLE_POINTS = {...}` |

Người chơi ngoài danh sách có thể thêm ngay trong app. App nhớ tên đó trên máy cho các ván sau.

---

## ⚠️ Lưu ý

- **Luật nhà:** app làm theo luật Ultimate Werewolf kết hợp **luật riêng của nhóm**. Vài ví dụ:
  - **Thợ Săn:** chết ban đêm thì bắn người mình nhắm đêm đó. Bị treo cổ thì **không** được bắn.
  - **Người Hầu Tận Tụy:** ngay trước khi người bị treo cổ lật bài, Người Hầu có thể lộ diện để nhận vai của người đó. Người bị treo chết với lá Người Hầu, nên không dùng được chức năng khi chết.
  - **Tiên Tri:** mặc định chỉ báo 👍 Là Sói / 👎 Không phải Sói (bật lá "A HOẶC B" trong Admin Actions).
  - **Con Ma:** đã chết vẫn chơi cho phe Dân nên không được xem vai và nhật ký.
  - Người bị cấm túc không thể bị treo cổ.
  - Du Côn còn sống và cả 2 mục tiêu đều đã chết thì Du Côn cướp phần thắng.
  - Già Làng chết vì bất kỳ lý do nào ngoài Sói cắn thì Dân Làng mất chức năng.

  Nếu nhóm bạn chơi luật khác, hãy chỉnh trong `index.html` hoặc thống nhất trước khi chơi.
- **Chức năng Admin** (Sống / Chết, đổi vai) là công cụ sửa nhanh của Quản trò. Nó **cố ý không** kích hoạt hiệu ứng dây chuyền (chết theo, thừa hưởng vai…) và không tự kiểm tra thắng thua.
- **Dữ liệu ván chỉ lưu trên máy Quản trò** (bộ nhớ trình duyệt), server không lưu ván. Đổi máy, đổi trình duyệt, dùng chế độ ẩn danh hoặc xoá dữ liệu trình duyệt sẽ mất:
  - ván đang chơi,
  - danh sách người chơi tự thêm,
  - các mẫu bộ bài đã lưu.
- **Server miễn phí trên Render sẽ ngủ** khi một lúc không ai dùng. Người vào đầu tiên có thể phải chờ khoảng một phút. Mẹo: mở link server vài phút trước giờ chơi để đánh thức trước.
- **Cần mạng ở lần mở đầu tiên** để tải giao diện (Tailwind CSS, Font Awesome, phông chữ) và thư viện xuất PDF.
- **Nên mở trên trình duyệt mới** (Chrome, Safari, Edge bản gần đây). Rung khi thao tác hoặc hết giờ không hoạt động trên iPhone (giới hạn của Safari).
- **Không để người chơi nhìn màn hình Quản trò** khi đang thao tác ban đêm. Chỉ đưa máy khi đã phóng to kết quả cần cho người chơi xem.
- **Danh sách tên và ảnh người chơi** trong file là của thành viên nhóm. Hãy cân nhắc trước khi để kho mã ở chế độ công khai (Public). Bản `index_no_avatar.html` đã bỏ sẵn ảnh.

---

## ✅ Kiểm thử tự động

Thư mục `tests/` chứa các bài kiểm tra chạy trên trình duyệt thật (Playwright). Chúng kiểm tra luật của từng vai, luồng chơi online, màn hình người chết, giao diện (nút đủ to, chữ đủ tương phản, cỡ chữ lớn không tràn màn hình…) và nút Ngẫu nhiên (400 bộ bài thử đều đúng luật).

Mỗi lần upload code, **GitHub Actions** tự chạy toàn bộ. Xem ở tab **Actions** của kho: ✅ xanh là ổn, ❌ đỏ là có gì đó hỏng.

---

## 📢 Miễn trừ trách nhiệm

- *Ma Sói* / *Ultimate Werewolf* là trò chơi do **Bézier Games** phát hành. Làng Xí Nghiệp Nợ là **công cụ hỗ trợ Quản trò do cộng đồng tự làm**. App **không** liên kết, **không** được tài trợ hay chứng nhận bởi nhà phát hành.
- Tên vai, mô tả luật và điểm cân bằng được viết lại hoặc ước lượng để chơi trong nhóm, có thể khác với bản chính thức.
- Biểu tượng vai, logo và giao diện do nhóm tự thiết kế. Nhạc nền và âm thanh được nhúng sẵn chỉ dùng cho mục đích giải trí, phi thương mại.
- Phần mềm được cung cấp **"nguyên trạng"**, không kèm bất kỳ bảo đảm nào. Người dùng tự chịu trách nhiệm khi sử dụng. Nhóm phát triển không chịu trách nhiệm cho bất kỳ thiệt hại hay tranh cãi nào phát sinh trong ván chơi. 🙂

## 🧱 Công nghệ

- **App Quản trò** (`index.html`) và **trang người chơi** (`play.html`): HTML + CSS + JavaScript thuần, mỗi phần nằm gọn trong một file.
  - Thư viện tải qua CDN: Tailwind CSS, Font Awesome, html2canvas + jsPDF (xuất PDF), Google Fonts.
  - Nhạc nền và biểu tượng vai nhúng sẵn trong file.
  - Dữ liệu ván lưu bằng `localStorage` của trình duyệt.
- **Server chơi online** (kho riêng `lang-xi-nghiep-no-server`): Node.js + WebSocket, chạy trên Render. Server chỉ chuyển tin giữa Quản trò và người chơi, **không lưu ván**. Server có khởi động lại thì máy Quản trò tự dựng lại phòng với cùng mã.

## 📄 Giấy phép

Phát hành theo **Giấy phép MIT**, xem file [LICENSE](LICENSE).
