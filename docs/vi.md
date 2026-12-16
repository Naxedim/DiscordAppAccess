# Discord App Access

Discord App Access là một tiện ích bổ sung của NVDA giúp việc sử dụng cả hai ứng dụng Discord trên máy tính để bàn dễ dàng hơn với trình đọc màn hình:

- **ứng dụng mới**, viết bằng Rust (Discord gọi là Phoenix; có thể chọn trong Cài đặt > Phoenix);
- **ứng dụng cũ**, xây dựng trên Chromium.

Tiện ích hoạt động với mọi ngôn ngữ của Discord: nó dựa vào cấu trúc của các ứng dụng, không bao giờ dựa vào văn bản của chúng. Các thông báo riêng của tiện ích và hướng dẫn này có sẵn trong 30 ngôn ngữ của Discord.

## Cài đặt

1. Tải tệp `.nvda-addon` từ [bản phát hành mới nhất](https://github.com/Naxedim/DiscordAppAccess/releases/latest), hoặc cài đặt tiện ích từ Add-on Store của NVDA.
2. Mở tệp và xác nhận: NVDA cài đặt tiện ích và yêu cầu khởi động lại.
3. Nếu bạn đã dùng tiện ích trước đó có tên "Discord Phoenix Access" hoặc "discordAccess", hãy gỡ bỏ nó: Discord App Access làm được mọi việc mà chúng đã làm.

Tiện ích cần NVDA 2025.1 trở lên.

## Ứng dụng mới (Phoenix)

Ứng dụng mới không cung cấp trang web cho NVDA: nếu không có tiện ích này thì hoàn toàn không có chế độ duyệt. Tiện ích xây dựng một chế độ duyệt, mô phỏng theo Discord trong trình duyệt web, với cùng các đề mục, vùng, danh sách và vai trò.

### Đọc cửa sổ

- Chế độ duyệt hoạt động như trên trang web: các phím mũi tên đọc cửa sổ, các phím điều hướng nhanh hoạt động (H cho từng tin nhắn, D cho các vùng, B cho các nút, K cho các liên kết, E cho các ô soạn thảo, F cho các trường biểu mẫu, I cho các mục danh sách), NVDA+F7 liệt kê các thành phần, Enter kích hoạt, Shift cùng các phím mũi tên chọn văn bản.
- NVDA+F5 đọc lại toàn bộ cửa sổ.
- Trang theo sát Discord: khi bạn chuyển kênh và khi có tin nhắn mới đến, mà bạn không cần làm gì.
- Mỗi tin nhắn là một mục danh sách; phần đầu của nó (tác giả và thời gian) là đề mục cấp 3. Tin nhắn nối tiếp một tin nhắn khác của cùng một người bắt đầu bằng thời gian của nó.
- Hộp thư đến, phần cài đặt, Soundboard và chia sẻ màn hình là các hộp thoại, có các đề mục của trang web.
- Enter trên một máy chủ hoặc một tin nhắn trực tiếp sẽ mở nó; Enter trên một danh mục kênh sẽ thu gọn hoặc mở rộng nó.
- Escape đóng hộp thoại bạn đang ở, ngay cả khi Discord để tiêu điểm ở nơi khác. Trong ô tin nhắn, Escape quay lại chế độ duyệt.

### Tin nhắn

- Khi bạn đến những tin nhắn đầu tiên của một kênh, các tin nhắn cũ hơn được tải về.
- Sau khi đã cuộn lên, nút "Đi đến tin nhắn mới nhất" nằm ngay sau tin nhắn cuối cùng đã tải, và Ctrl+End trong danh sách tin nhắn cũng làm điều tương tự: Discord quay xuống các tin nhắn gần đây nhất và con trỏ chuyển đến tin nhắn cuối cùng. Ở những nơi khác, Ctrl+End vẫn là phím của NVDA.
- Danh sách bạn bè, tin nhắn trực tiếp và thành viên tải phần còn lại của các mục khi bạn đến cuối danh sách.

### Viết và chính tả

Ứng dụng mới không cho NVDA biết những từ nào bị sai chính tả. Tiện ích dùng trình kiểm tra chính tả của Windows (cái mà Edge và Word dùng), theo ngôn ngữ NVDA của bạn, hoặc ngôn ngữ Windows nếu ngôn ngữ của NVDA không có từ điển.

- Trong ô tin nhắn, NVDA phát âm thanh lỗi chính tả khi bạn gõ một từ sai chính tả, và đọc các lỗi như trong trình duyệt.
- NVDA+alt+f liệt kê các lỗi chính tả của ô.
- Phím Applications trên một từ sai chính tả mở một menu: các gợi ý sửa, Bỏ qua, Thêm vào từ điển và menu riêng của Discord.

### Menu và công tắc

- Phím Applications và Shift+F10 mở menu của thành phần bạn đang ở (ứng dụng mới mở menu của thành phần dưới con chuột).
- Trong các menu, các phím mũi tên không còn bị kẹt ở hộp kiểm; phím mũi tên trái trong menu con quay lại tùy chọn đã mở nó.
- Micrô và âm thanh là các công tắc (phím X). Ctrl+Shift+M và Ctrl+Shift+D, các phím riêng của Discord, cho biết điều gì đã thay đổi.
- Các nút camera, chia sẻ màn hình và hoạt động cho biết chúng làm gì.

### Giọng nói

- Trong một kênh thoại, NVDA+alt+p cho biết độ trễ trung bình, độ trễ gần nhất và tỷ lệ mất gói. Tiện ích mở cửa sổ chi tiết giọng nói, đọc nó rồi đóng lại.

### Máy chủ

- Ctrl+6 mở mục thứ 6 của danh sách máy chủ trên các bàn phím mà phím này cho ra "-" (AZERTY của Pháp): ứng dụng mới tự nó không làm điều này.

## Ứng dụng cũ

- Menu ngữ cảnh (phím Applications trên một người, một kênh hoặc một tin nhắn) được đọc đầy đủ, kể cả những phần Discord bỏ ra khỏi tên tùy chọn; một tùy chọn mở menu con sẽ cho biết điều đó.
- Trên thanh trượt âm lượng người dùng, các phím mũi tên trái và phải thay đổi âm lượng, các phím mũi tên lên và xuống chuyển sang các tùy chọn khác của menu.
- Khi Discord bỏ tiêu điểm trên trang trong lúc menu vẫn còn mở, tiêu điểm quay lại tùy chọn cuối cùng. NVDA+alt+m làm việc này bằng tay.
- Danh sách máy chủ tự chuyển sang chế độ tiêu điểm: mỗi dòng một máy chủ.
- Các nút camera, chia sẻ màn hình và hoạt động cho biết chúng làm gì.

## Phím tắt

Tất cả các phím này chỉ hoạt động trong Discord. Có thể thay đổi chúng trong hộp thoại Cử chỉ đầu vào của NVDA, danh mục Discord.

| Phím | Hành động |
| --- | --- |
| NVDA+F5 | Ứng dụng mới: đọc lại toàn bộ cửa sổ |
| NVDA+F7 | Ứng dụng mới: danh sách các thành phần (đề mục, liên kết, nút...) |
| Escape | Ứng dụng mới: đóng hộp thoại bạn đang ở; trong ô tin nhắn, quay lại chế độ duyệt |
| Ctrl+End | Ứng dụng mới, trong danh sách tin nhắn sau khi cuộn lên: quay lại các tin nhắn gần đây nhất |
| Applications, Shift+F10 | Ứng dụng mới: menu của thành phần bạn đang ở; trên một từ sai chính tả, các gợi ý sửa |
| NVDA+alt+f | Liệt kê các lỗi chính tả của ô tin nhắn |
| NVDA+alt+p | Ứng dụng mới, trong một kênh thoại: cho biết ping của kết nối |
| Ctrl+Shift+M, Ctrl+Shift+D | Ứng dụng mới: các phím riêng của Discord cho micrô và âm thanh; NVDA cho biết điều gì đã thay đổi |
| Ctrl+6 | Ứng dụng mới, bàn phím mà phím này cho ra "-": mở mục thứ 6 của danh sách máy chủ |
| NVDA+alt+m | Ứng dụng cũ: quay lại tùy chọn menu cuối cùng |
| NVDA+alt+r | Viết báo cáo về thành phần hiện tại, trong cả hai ứng dụng |

## Cập nhật

Mỗi ngày một lần, tiện ích tìm phiên bản mới hơn trên GitHub và hỏi trước khi cài đặt: Cài đặt ngay, Ngày mai (cũng là Escape) hoặc Nhắc tôi sau 7 ngày. Việc kiểm tra này tắt khi tiện ích được cài từ Add-on Store của NVDA, nơi tự xử lý các bản cập nhật. Có thể gán một phím để kiểm tra thủ công trong hộp thoại Cử chỉ đầu vào của NVDA, danh mục Discord.

## Tiện ích làm gì thay bạn

Ứng dụng mới không cho NVDA cách làm một số việc. Chỉ trong những trường hợp này, tiện ích hành động như một người dùng, bên trong cửa sổ của Discord:

- **Con lăn chuột**: để tải các tin nhắn cũ hơn, đưa các tin nhắn gần đây trở lại, tải phần còn lại của một danh sách, và đưa một mục của danh sách vào vùng nhìn thấy trước khi menu của nó mở ra. Con lăn là một thông điệp gửi đến cửa sổ của Discord: con trỏ chuột không di chuyển.
- **Nhấp chuột phải**: phím Applications và Shift+F10 mở menu của thành phần bạn đang ở bằng một cú nhấp chuột phải tại vị trí của nó.
- **Phím**: việc thay một từ sai chính tả sẽ gõ phần sửa, qua các thông điệp gửi đến cửa sổ của Discord, không phải thao tác nhấn phím thật. Enter được gửi để mở một máy chủ, một tin nhắn trực tiếp, một nút có menu hoặc một cửa sổ; Escape được gửi sau khi tiêu điểm được đặt lại trong một hộp thoại, để Discord đóng nó.

Ở bất cứ nơi nào ứng dụng mới cung cấp cách thao tác qua UI Automation, tiện ích dùng cách đó và không gửi gì cả. Trong ứng dụng cũ, tiện ích chỉ chuyển các phím của chính bạn cho Discord.

## Quyền riêng tư và mạng

Kết nối duy nhất là việc kiểm tra cập nhật hằng ngày đến các bản phát hành GitHub của tiện ích này (không có khi được cài từ Add-on Store). Không có gì được thu thập hay gửi đi đâu cả.

## Báo cáo sự cố

1. Đi đến thành phần xảy ra sự cố và nhấn NVDA+alt+r: tiện ích viết một báo cáo và nói "Đã lưu báo cáo Discord".
2. Các báo cáo nằm trong thư mục `%APPDATA%\nvda\discordAppAccess-reports`. Chúng có thể chứa tên người, máy chủ và kênh: hãy đọc trước khi chia sẻ.
3. Mở một issue trên [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues) kèm báo cáo và những gì bạn đã làm.

## Các tiện ích khác

Discord App Access hoạt động cùng với tiện ích Discord Message Hotkeys: NVDA chỉ nạp một mô-đun cho Discord, vì vậy tiện ích này đặt mô-đun của mình lên trước và xây dựng dựa trên mô-đun kia, các phím của nó vẫn hoạt động. Không ứng dụng nào khác và không tiện ích nào khác bị ảnh hưởng.

## Giấy phép

GNU General Public License phiên bản 2. Tác giả: Naxedim.
