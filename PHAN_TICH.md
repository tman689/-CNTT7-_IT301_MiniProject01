PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION
- Họ tên: [Điền họ tên]
- Lớp: [Điền lớp]
- Link repository: [Dán link GitHub sau khi tạo repository]
- Máy đo (CPU, hệ điều hành) và phiên bản Python: [Điền thông tin máy và kết quả python --version]
Tài liệu này phân tích theo yêu cầu SRS VoltGo Station và cấu trúc mã nguồn starter-kit. Các số đo hiệu năng phải được chạy trên máy thực tế của sinh viên; không điền số liệu giả.

1. Lựa chọn cấu trúc dữ liệu
Chức năng	Cấu trúc đã chọn	Thao tác chính và Big-O	Lý do chọn	Phương án đã loại và vì sao
Hàng xe chờ (FR-01, FR-05)	LinkedQueue tự cài bằng Node, có head, tail, _size	enqueue: O(1); dequeue: O(1); size: O(1); roi_hang: O(n)	Hàng chờ cần xử lý FIFO. Có tail nên thêm cuối nhanh; có head nên lấy đầu nhanh. Dùng danh sách liên kết đúng ràng buộc C-02.	Không dùng list vì pop(0) cần dịch chuyển phần tử, O(n). Không dùng deque vì C-02 yêu cầu tự cài bằng Node.
Gọi xe luân phiên ưu tiên/thường (FR-06)	Hai LinkedQueue: một hàng ưu tiên và một hàng thường; thêm biến đếm số xe ưu tiên liên tiếp	Mỗi lần chọn hàng và gọi xe: O(1), không tính thao tác nhập/xếp xe	Tách hai mức ưu tiên giúp quản lý riêng. Bộ đếm cho phép sau 3 xe ưu tiên liên tiếp thì nhường lượt cho hàng thường nếu hàng thường còn xe.	Không gộp thành một list rồi tìm xe theo mức pin vì phải tìm/xóa phần tử, có thể O(n), đồng thời khó giữ FIFO riêng từng hàng.
Xe rời hàng chờ (FR-07)	Gọi roi_hang trên LinkedQueue ưu tiên, nếu không có thì gọi trên hàng thường	O(n)	Cần tìm đúng biển số và xóa node đầu tiên khớp, đồng thời cập nhật liên kết, head, tail, _size.	Không dùng list vì xóa phần tử giữa cần dịch chuyển các phần tử phía sau.
Lịch sạc có Hoàn tác, Làm lại (FR-03)	List ds_lich lưu thứ tự lịch; hai LinkedStack lưu lịch sử và thao tác chờ làm lại	Đặt lịch: O(n) do kiểm tra trùng; hủy lịch: O(n) do tìm và xóa; hoàn tác đặt: O(n) do xóa khỏi list; hoàn tác hủy: O(n) do chèn lại; thao tác stack: O(1)	Lịch cần giữ thứ tự lượt sạc và hỗ trợ truy cập theo vị trí. Stack phù hợp vì thao tác gần nhất phải được hoàn tác trước (LIFO).	Không dùng một stack duy nhất vì cần tách lịch sử đã làm và lịch sử chờ làm lại. Không dùng queue vì hoàn tác phải lấy thao tác gần nhất, không phải thao tác cũ nhất.
Danh sách 5 xe vừa gọi (FR-06)	collections.deque giới hạn tối đa 5 phần tử	Thêm xe mới và loại xe cũ nhất: O(1)	Cần giữ tối đa 5 xe gần nhất theo thứ tự cũ trước, mới sau. deque hỗ trợ thêm/xóa ở hai đầu hiệu quả. SRS cho phép dùng deque ở phần ứng dụng.	Không dùng list nếu thường xuyên xóa đầu bằng pop(0) vì thao tác đó O(n).
Tính tiền theo bậc (FR-08)	Đệ quy trên danh sách các bậc giá	O(k), với k là số bậc giá được xử lý; bộ nhớ ngăn xếp đệ quy O(k)	Yêu cầu SRS bắt buộc tính bằng đệ quy và không dùng vòng lặp, comprehension, sum, map, reduce.	Không dùng vòng lặp vì trái yêu cầu FR-08; không viết công thức cố định cho riêng 3 bậc vì không tổng quát với bảng giá khác.


2. Độ phức tạp các phương thức
Phương thức	Big-O (xấu nhất)	Lý do
LinkedQueue.enqueue	O(1)	Nối node mới vào tail, không cần duyệt hàng.
LinkedQueue.dequeue	O(1)	Lấy node tại head và cập nhật head; nếu hết phần tử thì đặt cả head, tail về None.
LinkedQueue.roi_hang	O(n)	Có thể phải duyệt tối đa n node để tìm giá trị cần xóa.
LichSac.huy_lich	O(n)	Tìm biển số trong ds_lich và xóa phần tử tại vị trí tìm được.
LichSac.hoan_tac (thao tác đặt)	O(n)	Cần tìm biển số trong list rồi xóa; thao tác lấy từ stack là O(1).
LichSac.hoan_tac (thao tác hủy)	O(n)	Chèn biển số trở lại list tại vị trí cũ; các phần tử phía sau có thể phải dịch chuyển.
TramSac.xe_den	O(n)	Kiểm tra biển số đã tồn tại trong hai hàng bằng cách duyệt dữ liệu trước khi thêm.
TramSac.goi_xe	O(1)	Chỉ kiểm tra trạng thái hai hàng, bộ đếm ưu tiên và lấy đầu một hàng đợi.


3. Số đo hiệu năng (chức năng 10 trên máy của bạn)
Chạy chương trình trong thư mục voltgo_station, chọn chức năng 10. Chức năng này đo thời gian lấy hết phần tử đã được chuẩn bị sẵn bằng list.pop(0), LinkedQueue.dequeue() và deque.popleft() với n = 20000, 40000, 80000.
3.1. Bảng kết quả
Dán nguyên bảng được in ra từ chức năng 10 sau khi chạy trên máy của bạn:
[DÁN KẾT QUẢ THỰC TẾ TỪ CHỨC NĂNG 10 VÀO ĐÂY]
3.2. Nhận xét
Không thể kết luận hệ số tăng thời gian khi n gấp đôi nếu chưa có số đo thực tế. Sau khi chạy, so sánh từng cột theo công thức:
- Hệ số tăng của list = thời gian list ở n mới / thời gian list ở n trước.
- Hệ số tăng của LinkedQueue = thời gian LinkedQueue ở n mới / thời gian LinkedQueue ở n trước.
- Hệ số tăng của deque = thời gian deque ở n mới / thời gian deque ở n trước.
Về lý thuyết, lấy đầu list bằng pop(0) có thể tốn O(n) cho mỗi lần lấy do phải dịch chuyển phần tử, nên lấy hết n phần tử có tổng chi phí O(n²). Với LinkedQueue.dequeue() và deque.popleft(), mỗi lần lấy đầu là O(1), nên lấy hết n phần tử có tổng chi phí O(n). Kết quả đo thực tế có thể dao động theo CPU, hệ điều hành và tải máy tại thời điểm chạy.

Kết luận: Với hàng chờ của VoltGo, LinkedQueue đáp ứng yêu cầu tự cài bằng Node và thao tác lấy/thêm đầu-cuối O(1). deque cũng có hiệu năng tốt nhưng không thay thế LinkedQueue ở phần bắt buộc tự cài cấu trúc dữ liệu.
4. Phân tích mã do AI sinh (ai_thong_ke.py)
Hàm	Đúng/Sai với yêu cầu	Big-O	Giải thích
ai_tong_kwh	Đúng với dữ liệu đầu vào đúng định dạng	O(n)	Duyệt từng phiên đúng một lần và cộng kwh. Hàm đáp ứng yêu cầu tính tổng kWh của mọi phiên.
ai_bo_phien_xong	Sai	O(n²) trong trường hợp xấu nhất	"Hàm xóa phần tử trực tiếp khỏi list trong lúc duyệt chính list đó. Việc xóa làm dịch chuyển phần tử và có thể khiến phần tử ""xong"" đứng liền nhau bị bỏ qua. Ngoài ra, hàm làm thay đổi danh sách đầu vào, trái yêu cầu."
ai_dem_luot	Đúng về kết quả với dữ liệu biển số thông thường; chưa tốt về hiệu năng	O(n²) trong trường hợp xấu nhất	Hàm đếm số lần xuất hiện của từng biển số và giữ thứ tự xuất hiện đầu tiên. Tuy nhiên, mỗi lượt có thể duyệt danh sách kết quả và gọi count, nên tổng thời gian có thể tăng bậc hai. Không dùng dict/`set` cũng phù hợp ràng buộc C-03.
bo_phien_xong (bản sửa)	Đúng nếu cài đặt bằng cách tạo list kết quả mới	O(n)	"Duyệt danh sách đầu vào một lần, thêm các phiên có trang_thai khác ""xong"" vào list mới. Không xóa hoặc sửa dữ liệu đầu vào và giữ nguyên thứ tự."