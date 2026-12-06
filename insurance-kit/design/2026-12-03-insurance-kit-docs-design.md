# Insurance Kit – bộ tài liệu cho Allianz pre-PoC trial (thiết kế)

Ngày: 2026-12-03 · Chủ: Tan · Trạng thái: bản nháp chờ duyệt

## 1. Mục đích và lý do

Allianz muốn chạy **pre-PoC trial** với taskforce team trước Giáng sinh (ghi chú của Tom, Aidan chuyển tiếp 25/11):

- Đợt 1: 4 kit cho Allianz + 2 kit cho Tom và Jonathan tự theo dõi = 6 kit. Chạy từ tháng 12 đến cuối tháng 1, được phép sửa/đổi trong lúc chạy.
- Đợt 2 (sau tháng 1): executive team, thêm 6–8 kit.
- Kit phải đầy đủ: app + thiết bị + màn hình.
- Allianz **bắt buộc có 3 tài liệu**: user guide, installation guide, plumbing fitment guide.

Tom nhận kit ở HCM ngày **10/12/2026**. Tài liệu phải đi cùng kit, để Tom, taskforce và thợ ống nước làm được việc mà không cần team HCM có mặt.

Kết quả thành công: một thành viên taskforce không có chuyên môn mở hộp, tự lắp, liên kết app và thấy được một cảnh báo rò rỉ dẫn tới van đóng, chỉ bằng cách đọc tài liệu. Một thợ ống nước lắp được van vào ống thật chỉ bằng plumbing guide.

## 2. Bộ kit (theo hiện trạng 30/11)

- **Allianz wall panel (LCD)**: màn hình gắn tường, có LoRa SX1262 bên trong nên đóng luôn vai trò **LoRa gateway**. Kit **không dùng ACB-M**. Kết nối Wi-Fi lên backend. Mỗi LCD nhận tối đa 12 thiết bị, trong đó tối đa 4 van.
- **Thiết bị LoRa**: Micro Edge (đồng hồ nước dạng xung), ME Optical (đọc đồng hồ nước bằng quang học), leak disc (bộ PoC có 1 cái, bộ đầy đủ có 4), van khoá (thân van Navarch + board điều khiển V0.3, có nút cảm ứng).
- **App Allianz Home** (iOS/Android): đăng nhập bằng username, tạo home, liên kết LCD bằng mã 6 số hoặc QR, installer handover, push cảnh báo rò rỉ, đóng/mở van, leak alert và claim.
- Kit được **ghép cặp sẵn ở HCM** (script POC-09). Người lắp không phải pair từ đầu.

## 3. Người đọc và tài liệu

| Tài liệu | Người đọc | Phạm vi |
|---|---|---|
| **Installation Guide** | Tom, hoặc thành viên taskforce tự lắp (không chuyên) | Danh sách đồ trong hộp; chọn vị trí và gắn LCD; cấp nguồn; Wi-Fi; cài app, tạo home, liên kết LCD (mã 6 số / QR); lắp ME / ME Optical lên đồng hồ nước (không cắt ống); đặt leak disc; van: **hai nhánh** – (a) đã có thợ lắp vào ống → kiểm tra, (b) **chế độ demo**: cấp nguồn, đặt ngoài, không nối ống, chỉ để thấy đóng/mở; kiểm tra cuối: mọi thiết bị hiện trên LCD, thử cảnh báo bằng cách nhúng leak disc vào nước; ghép cặp lại một thiết bị (phụ lục, dùng khi thay thiết bị trong lúc trial) |
| **Plumbing Fitment Guide** | Thợ ống nước có giấy phép ở Úc | Vị trí van so với stopcock / đồng hồ nước; ống hỗ trợ và kiểu nối; hướng dòng chảy; nguồn và anten của van; xả khí và kiểm tra rò; thử đóng/mở; lưu ý trial: van **chưa có chứng nhận WaterMark**, lắp tạm cho mục đích thử nghiệm, có cách tháo trả nguyên trạng |
| **User Guide** | Thành viên taskforce, dùng hằng ngày | Đọc màn hình LCD (Home, Water, cảnh báo); khi có cảnh báo rò rỉ thì làm gì (đóng van, Ignore, mở lại); điều khiển van từ LCD, app và nút cảm ứng trên van; thông báo đẩy; pin và thiết bị offline; factory reset; liên hệ hỗ trợ trong trial |

Không nằm trong phạm vi: mục cyber security / tuân thủ, chi tiết cloud, insurer API, tài liệu cho executive team đợt 2 (sẽ cập nhật sau từ bộ này), bản tiếng Việt.

## 4. Các cách đã cân nhắc

- **A. Ba PDF riêng, nguồn markdown, build bằng pdf-toolkit sẵn có** — *đã chọn.* Khớp yêu cầu 3 tài liệu của Allianz; thợ chỉ nhận phần của mình; dùng lại engine, template và pipeline A4/A5 đã chạy thật cho Zoneconnex; sửa trong trial = sửa markdown + build lại.
- B. Một manual chung chia ba phần — dễ giữ nhất quán nhưng thợ nhận 30–40 trang, không khớp yêu cầu.
- C. Google Docs / Claude Docs — dễ sửa chung nhưng bố cục in và ảnh khó kiểm soát, mất pipeline A5.

## 5. Quyết định cách làm

- **Repo**: git repo local mới `/home/tanlm/work/insurance-kit-docs`, **không có remote, không push** cho tới khi Tan cho phép. Không đưa lên `rubix-ce-docs` (site public).
- **Ngôn ngữ tài liệu**: tiếng Anh (Úc), đơn vị mét, kiểu ngày dd/mm/yyyy.
- **Công cụ**: copy `pdf-toolkit/` từ `rubix-ce-docs/docs/Zone Controller Stack/pdf-toolkit` (nhánh `Product-Release-2026`). Toolkit dùng đường dẫn tương đối, mọi thông tin sản phẩm nằm trong `project.toml`. Việc cần làm: `project.toml` mới (3 guide, back page, assets), một skin mới thay `anywair-skin.css`, ảnh bìa/logo mới. Không sửa `engine.css` trừ khi thiếu token.
- **Khổ**: A5 để in kèm kit, A4 để gửi qua email. Plumbing guide có thể chỉ cần A4 (để builder quyết).
- **Nhãn trial**: mỗi tài liệu ghi "Pre-PoC Trial – Version 0.x – <ngày>" trên bìa và chân trang, kèm liên hệ hỗ trợ.
- **Ảnh chụp màn hình**: LCD và app phải lấy từ firmware/app đúng bản giao ngày 10/12. Trước đó dùng khung tạm có ghi rõ tên ảnh cần chụp. Danh sách ảnh cần chụp là một đầu ra riêng để giao cho team.
- **Cấu trúc repo**:
  ```
  insurance-kit-docs/
    guides/Installation Guide.md
    guides/Plumbing Fitment Guide.md
    guides/User Guide.md
    guides/img/{lcd,app,devices,plumbing}/
    pdf-toolkit/   (copy, cấu hình lại)
    pdfs/          (đầu ra build, có commit để gửi)
    docs/superpowers/specs/
  ```

## 6. Nguồn nội dung

- `~/Downloads/Insurance Automation.pdf` (76 trang, 28/09) – mô tả thiết bị và luật phát hiện rò. Lưu ý: tài liệu này còn giả định ACB-M, phần đó đã lỗi thời.
- `nube-pm-setup/drafts/report-fw-2026-11-30.md` – hiện trạng LCD, app, backend, van.
- Các repo `allianz-dashboard-lcd-firmware`, `allianz-home-app`, `valve-fw`, `lcd-os-sdk` – tên màn hình, luồng onboarding, thao tác van.
- Demo script #144 và kết quả dry run 28/11, 5/12.
- Template trong `rubix-ce-docs/templates/` làm khung chương.

## 7. Lịch

- 05/12: bản nháp v0.1 cả 3 tài liệu (khung + nội dung chữ, ảnh tạm) + danh sách ảnh cần chụp.
- 08/12: thay ảnh thật từ bản firmware freeze, Tan review.
- 09/12: build v1.0 PDF (Installation + User: A4 + A5; Plumbing: A4), in A5 kèm 6 kit.
- Trong trial: cập nhật theo phản hồi, tăng version.

## 8. Còn để builder quyết

Thứ tự chương chi tiết trong từng guide, cách viết từng bước, cỡ ảnh theo tier của toolkit, plumbing guide có cần A5 không, nội dung phụ lục khắc phục sự cố.

### Quyết định của Claude sau builder check (Tan kiểm tra lại)

- **Van chạy pin** (theo `drafts/valve-power.md`), nên không cần thợ điện cho van.
- **Không nhắc tới nút cảm ứng trên van** trong v1.0. Báo cáo 30/11 cho biết nút không hoạt động khi chạm qua vỏ nhựa và hay bị bấm nhầm. Van chỉ được điều khiển từ LCD và app.
- **Không có phần claim** trong User Guide v1.0. Trong trial chỉ hướng dẫn: báo cho đầu mối trial, sau đó làm theo quy trình thông thường của Allianz.

## 9. Câu hỏi còn mở (cần Tan trả lời)

- **Thương hiệu — đã trả lời (Tan, 03/12):** dùng Allianz. Logo lấy từ repo `NubeIO/allianz-home-app`, file `design/brand/allianz_wordmark.svg` (wordmark) và `allianz_mark.svg`. Màu chính lấy theo token `accent` `#003781`. Lưu ý: đây là **logo tạm**, vẽ lại từ ảnh raster trong Figma ngày 28/11, phải thay bằng SVG chính thức khi Allianz gửi. Skin mới đặt tên `allianz-skin.css`.
- **Van — đã trả lời:** đợt 1 **chưa có nhà nào lắp van vào ống**, cả 6 kit chạy van ở chế độ demo. Thông số lắp van tạm thời chưa cần.
- **Nguồn LCD — đã trả lời:** cấp nguồn bằng **USB**. Taskforce tự lắp được, không cần thợ điện.
- **App — đã trả lời:** phát hành dạng **APK Android** trước. Người dùng iPhone chưa dùng được app trong đợt 1.
- **Wi-Fi — đã trả lời:** nhập trên **LCD**.
- **Kit — đã trả lời:** **6 kit giống nhau**.
- **Hỗ trợ — đã trả lời:** đầu mối là **Jonathan / Tom**.

### Quyết định của Claude từ các câu trả lời trên (Tan kiểm tra lại)

- **Plumbing Fitment Guide làm bản mỏng v0.1**: dùng để giao đủ 3 tài liệu cho Allianz, nhưng ghi rõ "chưa dùng để lắp thật trong đợt 1". Nội dung gồm vị trí van trong hệ thống nước, các bước lắp tổng quát, kiểm tra sau khi lắp, cách tháo trả nguyên trạng, và lưu ý van chưa có WaterMark. Mọi thông số (cỡ ống, ren, phụ kiện, hướng lắp) để ô **TBC**. Chỉ build A4.
- **Thành phần mỗi kit** theo bộ PoC baseline: 1 LCD + cáp/adapter USB, 1 Micro Edge, 1 ME Optical, 1 leak disc, 1 van. Installation Guide dùng một danh sách đồ trong hộp duy nhất. *Cần Tom/Hoai xác nhận trước ngày 09/12.*
- **POC-09**: giả định script đã ghép cặp sẵn các thiết bị LoRa với LCD, nhưng chưa có Wi-Fi và home. Thứ tự lắp đặt: cấp nguồn USB → nhập Wi-Fi trên LCD → cài APK → tài khoản → tạo home → liên kết LCD bằng mã 6 số → kiểm tra thiết bị.
- **Tài khoản app**: viết theo luồng người dùng tự đăng ký/đăng nhập bằng username. Nếu team tạo sẵn tài khoản thì chỉ cần thay một bước. *TBC.*
- **Cài APK**: có hướng dẫn cho phép cài từ nguồn ngoài (unknown sources) trên Android. Link hoặc QR tải APK để ô TBC. Ghi rõ trong đợt 1 chưa hỗ trợ iPhone.
- **Liên hệ hỗ trợ**: ghi tên Jonathan và Tom. Email và điện thoại để ô TBC, Tom điền trước khi in. Khung giờ theo AEST.
- **Loại đồng hồ ME Optical hỗ trợ**: để ô TBC, kèm ảnh mẫu đồng hồ đã thử.
- Mọi ô **TBC** được đánh dấu cùng một kiểu, có danh sách tổng hợp ở cuối repo (`TBC.md`) để Tan gửi Tom một lần.
