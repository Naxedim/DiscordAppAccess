# Discord App Access

Giúp cả hai ứng dụng Discord trên máy tính dùng được với NVDA: ứng dụng mới (Phoenix) và ứng dụng cũ hơn. Hoạt động với mọi ngôn ngữ của Discord. Yêu cầu NVDA 2025.1 trở lên.

## Hai cách dùng Discord

Trong ứng dụng mới, nhấn NVDA+alt+n để chuyển qua lại giữa hai cách, bất cứ lúc nào; NVDA cho biết cách nào đang bật. Lựa chọn được giữ lại sau khi khởi động lại NVDA.

- Cách của add-on (mặc định bật): chế độ duyệt, như trên trang web, với mọi cải tiến mô tả bên dưới.
- Cách riêng của Discord: add-on không tạo trang. Bạn di chuyển bằng các phím của chính Discord (Tab, phím mũi tên, F6), và mọi phím của Discord đều đến được Discord, chẳng hạn Q, R hoặc E trên một tin nhắn.

Lựa chọn này cũng có trong cài đặt NVDA, danh mục Discord App Access: “Dùng chế độ duyệt trong ứng dụng Discord mới”. Ứng dụng cũ vốn đã là một trang web: nó luôn giữ chế độ duyệt, và ở đó chỉ cần NVDA+phím cách là dùng được các phím riêng của Discord.

## Phím

Các phím này chỉ hoạt động trong Discord. Các phím bắt đầu bằng NVDA+alt có thể thay đổi: khi đang ở trong Discord, mở menu NVDA, Tùy Chọn, Quản lý thao tác, danh mục Discord.

- NVDA+F5: đọc lại toàn bộ cửa sổ (ứng dụng mới).
- NVDA+F7: danh sách tiêu đề, liên kết, nút và các phần tử khác (ứng dụng mới).
- Escape: đóng hộp thoại bạn đang ở; trong ô tin nhắn, quay lại chế độ duyệt.
- Ctrl+End: trong danh sách tin nhắn, đi đến tin nhắn cuối cùng.
- Applications hoặc Shift+F10: menu của phần tử bạn đang ở; trên một từ sai chính tả, các gợi ý sửa.
- NVDA+alt+f: liệt kê các lỗi chính tả của ô tin nhắn.
- NVDA+alt+p: trong kênh thoại, đọc độ trễ ping; nhấn hai lần để đọc cả mức trung bình và tỷ lệ mất gói (ứng dụng mới).
- NVDA+alt+i: đọc tin nhắn cuối cùng, rồi các tin nhắn trước đó; NVDA+alt+o quay lại phía tin cuối cùng. Bạn vẫn ở nguyên vị trí, kể cả khi đang viết dở câu (ứng dụng mới).
- NVDA+alt+a: tự động đọc tin nhắn mới, hoặc ngừng việc đó (ứng dụng mới).
- NVDA+alt+e: cho biết ai đang gõ (ứng dụng mới).
- NVDA+alt+v: đặt dấu mốc trên kênh hoặc máy chủ bạn đang ở, hoặc xóa nó; NVDA+alt+d: danh sách dấu mốc; NVDA+alt+q và NVDA+alt+w: dấu mốc trước và tiếp theo (ứng dụng mới, thử nghiệm, mặc định tắt).
- Ctrl+Shift+M và Ctrl+Shift+D: phím của Discord cho micrô và âm thanh; NVDA cho biết điều gì đã thay đổi.
- Ctrl+6: mở máy chủ thứ 6, trên các bàn phím mà phím này cho ra "-" (AZERTY của Pháp).
- NVDA+alt+m: quay lại tùy chọn menu cuối cùng (ứng dụng cũ).
- NVDA+alt+r: lưu báo cáo ẩn danh về phần tử hiện tại.
- NVDA+alt+n: chuyển qua lại giữa cách của add-on và cách riêng của Discord, chế độ duyệt bật hoặc tắt (ứng dụng mới).

## Cài đặt

Trong cài đặt NVDA, danh mục Discord App Access có mười hai tùy chọn và hai nút:

- Dùng chế độ duyệt trong ứng dụng Discord mới (mặc định bật). Khi tắt, add-on không tạo trang: bạn dùng khả năng truy cập bằng bàn phím của chính Discord (Tab, phím mũi tên, F6), và mọi phím của Discord đều đến được Discord, chẳng hạn Q, R hoặc E trên một tin nhắn. NVDA+alt+n cũng làm điều tương tự. Ứng dụng cũ không thay đổi.
- Tiêu điểm khi mở một kênh (mặc định là “Trong ô nhập tin nhắn”): trong cả hai ứng dụng. Ở kênh mà bạn không thể viết, lựa chọn đầu tiên đọc tin nhắn cuối cùng.
- Tự động đọc tin nhắn mới của kênh đang mở (mặc định tắt): NVDA đọc tên người gửi và nội dung của từng tin nhắn đến trong khi bạn vẫn ở ô nhập tin nhắn. Trong một kênh rất sôi nổi, nó nói thường xuyên. NVDA+alt+a cũng làm việc này.
- Thông báo tin nhắn mới theo kiểu (mặc định là “Người gửi và nội dung”): người gửi và nội dung, chỉ người gửi, hoặc chỉ một âm thanh ngắn.
- Số tin nhắn mới tối đa được đọc cùng lúc (mặc định 5, từ 1 đến 20): khi có nhiều tin hơn đến cùng lúc, NVDA cho biết có bao nhiêu tin, rồi chỉ đọc những tin cuối cùng.
- Độ dài của tin nhắn mới (mặc định là “Toàn bộ tin nhắn”): với tin nhắn dài, NVDA dừng sau 100, 200, 500 hoặc 1000 ký tự và cho biết tin nhắn đã bị cắt. NVDA+alt+i luôn đọc toàn bộ tin nhắn.
- Thời gian của tin nhắn (mặc định là “Khi đọc lại tin nhắn”): không bao giờ đọc, đọc khi dùng NVDA+alt+i và NVDA+alt+o, hoặc luôn đọc, kể cả khi tin nhắn đến.
- Thông báo ai đang gõ trong cuộc trò chuyện đang mở (mặc định bật), như trong ứng dụng cũ.
- Ngôn ngữ kiểm tra chính tả (mặc định là “Tự động”, tức ngôn ngữ của NVDA): một trong các ngôn ngữ mà Windows có từ điển.
- Dùng dấu mốc trên kênh và máy chủ (thử nghiệm, mặc định tắt): chỉ trong ứng dụng mới. Dấu mốc đánh dấu một kênh hoặc máy chủ để bạn nhanh chóng tìm lại. Trong danh sách (NVDA+alt+d), Enter mở dấu mốc, kể cả trên máy chủ khác, còn Delete xóa nó. Danh sách có dạng cây: mỗi máy chủ, bên dưới là các kênh của nó. NVDA+alt+q và NVDA+alt+w chỉ di chuyển tiêu điểm, giữa các dấu mốc của máy chủ đang mở. Không bao giờ tự vào kênh thoại: tiêu điểm chuyển đến kênh, và bạn nhấn Enter. Dấu mốc chỉ được lưu trên máy tính của bạn.
- Tự động kiểm tra cập nhật trên GitHub (không hiển thị khi add-on đến từ Add-on Store).
- Đề xuất cả bản phát hành trước (mặc định tắt; không hiển thị khi add-on đến từ Add-on Store). Bản phát hành trước là các bản thử nghiệm được đăng trên GitHub trước bản chính thức. Chúng ít được kiểm thử hơn và có thể có nhiều lỗi hơn các bản ổn định.
- Kiểm tra bản ổn định và Kiểm tra bản phát hành trước: hai nút tìm ngay trên GitHub (không hiển thị khi add-on đến từ Add-on Store).

## Ứng dụng mới

- Quyền truy cập bàn phím riêng của Discord hoạt động: F6 chuyển giữa các vùng của nó, Tab chuyển giữa các phần tử. Add-on thêm chế độ duyệt lên trên, như với ứng dụng cũ.
- Trong các cửa sổ của Discord (tin nhắn đã ghim, hộp thư đến), tin nhắn dưới con trỏ NVDA được rê chuột lên, nên có thể tiếp cận các nút chỉ hiện khi rê chuột, như "Chuyển đến". Discord phải ở nền trước.
- Chế độ duyệt hoạt động như trên trang web: phím mũi tên, phím điều hướng nhanh (H cho tin nhắn, D cho vùng, B cho nút, K cho liên kết, E cho ô soạn thảo, I cho mục danh sách), Enter để kích hoạt.
- Trang tự theo dõi Discord: tin nhắn mới, thay đổi kênh.
- Khi bạn đổi kênh, tiêu điểm chuyển đến ô nhập tin nhắn; ở nơi bạn không thể viết, con trỏ chuyển đến tin nhắn cuối cùng.
- Tin nhắn cũ hơn được tải khi bạn lên đầu kênh; các danh sách dài (bạn bè, thành viên) được tải khi bạn xuống cuối danh sách.
- Enter trên một máy chủ hoặc tin nhắn trực tiếp sẽ mở nó; trên một danh mục kênh, sẽ thu gọn hoặc mở rộng.
- Từ sai chính tả phát âm thanh lỗi của NVDA khi bạn gõ.
- Micrô và âm thanh là các công tắc: nhấn X để đến chúng.
- Dấu phẩy và Shift+dấu phẩy nhảy đến cuối hoặc đầu của danh sách hoặc tin nhắn.
- Nếu Discord bị treo, NVDA sẽ báo cho bạn thay vì treo theo.

## Ứng dụng cũ

- Menu ngữ cảnh được đọc đầy đủ; trên thanh trượt âm lượng người dùng, trái và phải đổi âm lượng, lên và xuống di chuyển trong menu.
- Danh sách máy chủ tự chuyển sang chế độ tập trung.
- Khi bạn đổi kênh, tiêu điểm chuyển đến ô nhập tin nhắn, không phải danh sách thành viên, và chế độ duyệt vẫn bật: nhấn Enter để viết.

## Cập nhật

Mỗi khi NVDA khởi động, rồi cứ 3 giờ một lần, add-on kiểm tra GitHub xem có phiên bản mới không và hỏi trước khi cài: ngay, ngày mai, sau 3 ngày hoặc sau 7 ngày. Đóng câu hỏi sẽ hoãn lại một ngày. Khi đánh dấu “Đề xuất cả bản phát hành trước”, add-on cũng đề xuất các bản thử nghiệm và nói rõ điều đó trong câu hỏi. Bản phát hành trước ít được kiểm thử hơn và có thể có nhiều lỗi hơn các bản ổn định. Sẽ không kiểm tra nếu add-on được cài từ Add-on Store: Store sẽ cập nhật.

## Báo cáo sự cố

Nhấn NVDA+alt+r trên phần tử gặp sự cố. Báo cáo được lưu trong `%APPDATA%\nvda\discordAppAccess-reports`. Báo cáo ẩn danh: tên người, máy chủ và kênh, tin nhắn và con số được thay bằng mã trung tính (m1, m2, 0) trước khi lưu tệp. Gửi kèm mô tả trên [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues).

Mọi câu hỏi, ý tưởng và góp ý đều được hoan nghênh trong [thảo luận](https://github.com/Naxedim/DiscordAppAccess/discussions).

## Giấy phép

GNU General Public License version 2. Tác giả: Naxedim.

## Ghi chú phát hành

Phiên bản mới nhất nằm trên cùng.

### 1.5.1

#### Tính năng mới

- Ứng dụng mới: bạn chọn cách thông báo tin nhắn mới (người gửi và nội dung, chỉ người gửi, hoặc âm thanh), số tin được đọc cùng lúc và độ dài được đọc.
- Ứng dụng mới: bạn chọn khi nào thời gian của tin nhắn được đọc.
- Ứng dụng mới: bạn chọn ngôn ngữ kiểm tra chính tả.
- Cả hai ứng dụng: bạn chọn nơi tiêu điểm chuyển đến khi mở một kênh (ô nhập tin nhắn, tin nhắn cuối cùng, hoặc nơi Discord đặt).
- Ứng dụng mới, thử nghiệm: dấu mốc trên kênh và máy chủ, để nhanh chóng tìm lại. Bật trong cài đặt.

#### Đã sửa

- Ứng dụng mới: từ sai chính tả được thay thế sớm hơn sau khi bạn chọn gợi ý sửa.

### 1.5.0

#### Tính năng mới

- Ứng dụng mới: NVDA có thể đọc tin nhắn mới của kênh đang mở ngay khi chúng đến. Mặc định tắt; NVDA+alt+a bật hoặc tắt tính năng này.
- Ứng dụng mới: NVDA+alt+i và NVDA+alt+o đọc lại các tin nhắn cuối cùng mà không rời ô nhập tin nhắn.
- Ứng dụng mới: NVDA cho biết ai đang gõ, như trong ứng dụng cũ; NVDA+alt+e cho biết điều đó khi cần.
- Ứng dụng cũ: NVDA+alt+n và NVDA+alt+p thông báo rằng chúng dành cho ứng dụng mới.

#### Đã sửa

- Ứng dụng mới: sau khi nhấn NVDA+alt+n, chế độ duyệt hoạt động ngay.
- Ứng dụng mới: khi bạn đổi kênh, tiêu điểm chuyển đến ô nhập tin nhắn mà không bị giành khỏi bạn nếu bạn đã đang làm việc khác.
- Ứng dụng mới: khi Discord bị treo, NVDA không còn chờ theo mà báo rằng Discord không phản hồi.
- Ứng dụng mới: văn bản bạn vừa gửi không còn bị đọc lại.
- Ứng dụng mới: K, B và F đặt con trỏ ngay trên phần tử, không còn ở ngay trước nó.
- Ứng dụng mới: NVDA+F7 sắp xếp tiêu đề theo cấp và thao tác đúng phần tử đã chọn dù trang đã thay đổi.
- Ứng dụng mới: Đọc tất cả không còn cuộn các tin nhắn trong khi đọc chúng.
- Ứng dụng mới: việc quay về các tin nhắn gần đây sẽ dừng ngay khi bạn làm việc khác.
- Ứng dụng mới: khi nhấn hai lần, NVDA+alt+p chỉ đọc chi tiết về kết nối thoại.
- Ứng dụng mới: NVDA+alt+r luôn ghi báo cáo, ngay cả khi không đọc được trang.
- Cả hai ứng dụng: bản cập nhật giờ được kiểm tra thực sự cứ 3 giờ một lần, và kiểm tra lại sau 5 phút khi không có mạng.
- Cả hai ứng dụng: khi có đề nghị cập nhật, tiêu điểm nằm ở Ngày mai, để phím Enter gõ đúng lúc đó không cài đặt bản cập nhật; câu hỏi được đọc lại khi bạn quay lại cửa sổ của nó.
- Cả hai ứng dụng: bản cập nhật đã cài đặt không còn được đề nghị lại trước khi NVDA khởi động lại.

### 1.4.2

#### Tính năng mới

- Ứng dụng mới: đọc nhanh hơn; tin nhắn mới hoặc biểu cảm chỉ làm mới phần cửa sổ nơi nó xảy ra.
- Ứng dụng mới: các ô tìm kiếm (tìm trong máy chủ, Ctrl+K, emoji) là ô soạn thảo; phím E đi đến chúng.
- Ứng dụng mới: NVDA+alt+p đọc độ trễ ping ngay; nhấn hai lần để đọc cả mức trung bình và tỷ lệ mất gói.
- Ứng dụng mới: phím D đến được mọi vùng của Discord, và kênh đang mở được thông báo là trang hiện tại.
- Ứng dụng mới: tùy chọn menu mở ra các tùy chọn khác được thông báo là menu con.
- Ứng dụng cũ: khi bạn đổi kênh, tiêu điểm chuyển đến ô nhập tin nhắn thay vì danh sách thành viên.
- Ứng dụng cũ: khi bạn đổi kênh, chế độ duyệt vẫn bật trong ô tin nhắn; nhấn Enter để viết.
- Ứng dụng cũ: NVDA+alt+n và cài đặt chế độ duyệt không còn áp dụng cho nó; nó luôn giữ chế độ duyệt.
- Cả hai ứng dụng: ở nơi bạn không thể viết, con trỏ chuyển đến tin nhắn cuối cùng và NVDA đọc tin đó.
- Cả hai ứng dụng: hai nút trong cài đặt, để kiểm tra bản cập nhật ổn định hoặc bản phát hành trước.
- Cả hai ứng dụng: bản cập nhật được kiểm tra mỗi khi NVDA khởi động và cứ 3 giờ một lần; có thể hoãn câu hỏi 1, 3 hoặc 7 ngày, và đóng câu hỏi sẽ hoãn lại một ngày.
- Cả hai ứng dụng: báo cáo không giữ lại gì của văn bản, kể cả độ dài của từ.
- Hướng dẫn này có ghi chú phát hành.

#### Đã sửa

- Ứng dụng mới: khi bạn đổi kênh, tiêu điểm chuyển đến ô nhập tin nhắn ổn định hơn.
- Ứng dụng mới: Ctrl+End trong danh sách tin nhắn luôn đi đến tin nhắn cuối cùng, và nhanh hơn nhiều.
- Ứng dụng mới: không còn từ nào của tin nhắn bị mất hoặc bị cắt.
- Ứng dụng mới: tin nhắn trong hộp thư đến được đọc kèm thời gian, và tên không còn bị đọc hai lần.
- Ứng dụng mới: khi phần tử dưới con trỏ biến mất, con trỏ ở lại gần vị trí cũ.
- Ứng dụng mới: phím Applications mở menu của đúng phần tử ngay cả khi nó nằm ngoài màn hình, rồi quay lại đúng chỗ cũ.
- Ứng dụng mới: hoạt động, thẻ máy chủ và thẻ liên kết được đọc đầy đủ.

### 1.4.0

#### Tính năng mới

- Cả hai ứng dụng: NVDA+alt+n chuyển qua lại giữa chế độ duyệt của add-on và khả năng truy cập bằng bàn phím của chính Discord.
- Cả hai ứng dụng: danh mục Discord App Access trong cài đặt NVDA.
- Cả hai ứng dụng: hướng dẫn này, bằng 30 ngôn ngữ của Discord.
- Cả hai ứng dụng: báo cáo ẩn danh.
- Ứng dụng mới: khi bạn đổi máy chủ hoặc kênh, tiêu điểm chuyển đến ô nhập tin nhắn.
- Ứng dụng mới: sau khi cuộn lên, một nút sau danh sách tin nhắn đưa bạn về các tin nhắn gần đây; Ctrl+End cũng làm điều tương tự.
- Ứng dụng mới: dấu phẩy và Shift+dấu phẩy nhảy đến cuối hoặc đầu của danh sách hoặc tin nhắn.
- Ứng dụng mới: Ctrl+6 mở máy chủ thứ 6 trên các bàn phím mà phím này cho ra "-".
- Ứng dụng mới: Enter thu gọn hoặc mở rộng danh mục kênh và mở các nút có menu.
- Ứng dụng mới: Escape đóng hộp thư đến, cài đặt và các hộp thoại khác; trong ô tin nhắn, phím này quay lại chế độ duyệt.
- Ứng dụng mới: có thể tiếp cận các nút chỉ hiện khi rê chuột, như "Chuyển đến".
- Ứng dụng mới: NVDA+alt+p đọc độ trễ ping trong kênh thoại.
- Ứng dụng mới: nếu Discord bị treo, NVDA sẽ báo cho bạn thay vì treo theo.

#### Đã sửa

- Ứng dụng mới: gõ trong ô tin nhắn không còn bị trễ.
- Ứng dụng mới: tin nhắn nhiều dòng được đọc đầy đủ, từng dòng một.
- Ứng dụng mới: tin nhắn tiếp theo tin khác của cùng một người đọc thời gian của nó.
- Ứng dụng mới: nội dung của tin nhắn đã chỉnh sửa không còn bị đọc như tiêu đề.
- Ứng dụng mới: tin nhắn cũ và các danh sách dài (bạn bè, thành viên) được tải đầy đủ khi bạn đọc.
- Ứng dụng mới: tin nhắn trực tiếp chưa đọc ở đầu danh sách máy chủ nằm mỗi tin một dòng, và tin nào cũng mở được.
- Ứng dụng mới: Enter không còn có thể vô tình gửi bản nháp.
- Ứng dụng mới: sau khi gửi tin nhắn, từ cuối cùng của nó không còn bị dính vào từ đầu tiên của tin tiếp theo.
- Ứng dụng mới: thời lượng cuộc gọi không còn ngắt lời đọc.
- Ứng dụng mới: trong cài đặt, nút chọn một đang được chọn được thông báo là đã chọn và các giá trị chỉ được đọc một lần.

### 1.3.1

#### Tính năng mới

- Cả hai ứng dụng: NVDA+alt+f liệt kê các lỗi chính tả của ô tin nhắn.
- Ứng dụng mới: từ sai chính tả phát âm thanh khi bạn gõ, và phím Applications đưa ra gợi ý sửa.
- Ứng dụng mới: tin nhắn cũ hơn được tải khi bạn lên đầu kênh.

#### Đã sửa

- Ứng dụng mới: trong ô tin nhắn, phím Applications mở menu của từ tại con trỏ.
- Ứng dụng mới: văn bản của ô tin nhắn chỉ được đọc một lần.

### 1.3.0

#### Tính năng mới

- Hỗ trợ ứng dụng Discord mới (Phoenix): chế độ duyệt như trên trang web, với phím điều hướng nhanh, tiêu đề và vùng, trên một trang tự theo dõi Discord.
- Ứng dụng mới: Enter trên một máy chủ hoặc tin nhắn trực tiếp sẽ mở nó.
- Ứng dụng mới: micrô và âm thanh là các công tắc; Ctrl+Shift+M và Ctrl+Shift+D cho biết điều gì đã thay đổi.
- Ứng dụng mới: phím Applications mở menu của phần tử bạn đang ở.

### 1.2.1

#### Đã sửa

- Câu hỏi cập nhật không còn làm NVDA bị treo, và được đọc trước các nút của nó.

### 1.2.0

#### Đã sửa

- Add-on hoạt động cùng với add-on Discord Message Hotkeys.

### 1.1.0

#### Tính năng mới

- Add-on kiểm tra bản cập nhật mỗi ngày một lần; bạn có thể cài ngay, hoặc được hỏi lại vào ngày mai hoặc sau 7 ngày.

### 1.0.0

Phiên bản công khai đầu tiên, cho ứng dụng cũ.

#### Tính năng mới

- Menu ngữ cảnh được đọc đầy đủ; trên thanh trượt âm lượng người dùng, lên và xuống di chuyển trong menu.
- Danh sách máy chủ tự chuyển sang chế độ tập trung.
- Các nút camera, chia sẻ màn hình và hoạt động cho biết chức năng của chúng.
- Add-on nói được 30 ngôn ngữ của Discord và kiểm tra bản cập nhật trên GitHub.
