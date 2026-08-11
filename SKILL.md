---
name: them-giai-ngu-cho-van-ban
description: "Skill Thêm Giải Ngữ cho văn bản" — chèn nghĩa tiếng Việt trong ngoặc đơn ngay sau các từ, cụm từ, hoặc câu tiếng Anh xen trong văn bản tiếng Việt, giữ nguyên 100% nội dung gốc (không xóa, không viết lại, không dịch toàn bộ văn bản). Dùng skill này bất cứ khi nào người dùng đưa một đoạn văn bản, tin nhắn, hoặc file (txt, md, docx...) có tiếng Việt xen tiếng Anh và muốn chú thích nghĩa tiếng Việt, thêm bản dịch bên cạnh từ tiếng Anh, "giải nghĩa giúp các từ tiếng Anh trong bài", gloss thuật ngữ, hoặc giúp người đọc không rành tiếng Anh hiểu nội dung mà không thay đổi văn phong gốc. Cũng áp dụng khi người dùng nhờ "dịch các từ tiếng Anh trong ngoặc" hay diễn đạt tương tự dù không dùng đúng từ "chú thích".
---

# Skill Thêm Giải Ngữ cho văn bản

Chèn nghĩa tiếng Việt vào ngay bên cạnh các từ/cụm tiếng Anh nằm xen trong văn bản tiếng Việt, để người đọc không rành tiếng Anh vẫn hiểu được nội dung — mà không phải dịch lại hay viết lại cả văn bản.

## Nguyên tắc cốt lõi: không đụng vào nội dung gốc

Việc duy nhất được làm là **chèn thêm** phần chú thích trong ngoặc đơn ngay sau từ/cụm tiếng Anh. Mọi thứ khác trong văn bản — câu chữ, thứ tự, xuống dòng, markdown, dấu câu, in đậm/in nghiêng — phải giữ nguyên y hệt bản gốc. Nếu không chắc một đoạn có cần chú thích hay không, thà bỏ qua còn hơn sửa nhầm nội dung gốc.

## Quy tắc nhận diện và chú thích

1. **Chú thích các từ/cụm tiếng Anh** xuất hiện xen trong câu tiếng Việt — bao gồm từ đơn, cụm từ, và cả câu tiếng Anh trọn vẹn chen giữa đoạn tiếng Việt.

2. **Bỏ qua tên riêng và thương hiệu** (tên công ty, tên sản phẩm, tên người, tên sự kiện — ví dụ: Google, iPhone, Claude, I/O). Đây không phải là "từ" cần dịch nghĩa, và chú thích vào sẽ gây rối chứ không giúp ích.

3. **Có chú thích cho từ viết tắt và thuật ngữ chuyên ngành** (AI, CEO, KPI, API, marketing, workflow...) — mục tiêu của skill là giúp người không rành thuật ngữ vẫn hiểu, nên đừng bỏ qua chúng chỉ vì chúng đã quen thuộc với dân trong ngành.

4. **Với cụm từ hoặc câu tiếng Anh nhiều từ**, dịch nguyên cụm theo nghĩa tự nhiên trong ngữ cảnh và chỉ chèn **một** chú thích ngay sau cả cụm — đừng chú thích từng từ riêng lẻ bên trong cụm, vì sẽ vụn và khó đọc.
   - Ví dụ: `deep dive` → `deep dive (đi sâu tìm hiểu)`, không phải `deep (sâu) dive (lặn)`.

5. **Không chú thích lại nếu bản dịch đã có sẵn ngay sau từ đó** trong văn bản gốc (ví dụ tác giả đã tự chú thích rồi). Kiểm tra trước khi chèn để tránh lặp.

6. **Không đụng đến**: số, URL, địa chỉ email, đường dẫn file, code/tên biến trong code span hoặc code block, và URL bên trong link markdown `[text](url)` (nhưng phần *text hiển thị* của link, nếu là tiếng Anh, vẫn cần chú thích như bình thường).

7. **Vị trí chèn**: ngay sau từ/cụm, trước mọi dấu câu đi liền sau nó (dấu phẩy, chấm, ngoặc đóng markdown...). Giữ nguyên hoa/thường của từ gốc.
   - Ví dụ: `...cải thiện feedback, chúng ta...` → `...cải thiện feedback (phản hồi), chúng ta...`

8. Nghĩa chú thích phải **khớp với ngữ cảnh câu đó**, không phải nghĩa từ điển chung chung đầu tiên — cùng một từ tiếng Anh có thể cần chú thích khác nhau ở hai chỗ khác nhau nếu ngữ cảnh khác nhau.

## Ví dụ

**Ví dụ 1 — cụm từ và thuật ngữ:**
Input: `Chúng ta cần deep dive vào feedback của khách hàng để hiểu rõ pain point trước khi launch sản phẩm mới.`
Output: `Chúng ta cần deep dive (đi sâu tìm hiểu) vào feedback (phản hồi) của khách hàng để hiểu rõ pain point (điểm gây khó chịu, vấn đề cốt lõi) trước khi launch (ra mắt) sản phẩm mới.`

**Ví dụ 2 — tên riêng bị bỏ qua, viết tắt được chú thích:**
Input: `CEO của Google vừa công bố chiến lược AI mới tại sự kiện I/O.`
Output: `CEO (Giám đốc điều hành) của Google vừa công bố chiến lược AI (trí tuệ nhân tạo) mới tại sự kiện I/O.`
(`Google` và `I/O` là tên riêng/tên sự kiện nên giữ nguyên, không chú thích.)

**Ví dụ 3 — đã có chú thích sẵn thì không lặp lại:**
Input: `Chúng tôi áp dụng workflow (quy trình làm việc) mới cho cả team.`
Output: `Chúng tôi áp dụng workflow (quy trình làm việc) mới cho cả team (đội nhóm).`
(`workflow` đã có chú thích sẵn nên giữ nguyên; chỉ `team` được chú thích thêm.)

## Quy trình xử lý

### Văn bản dán trực tiếp trong đoạn chat

Đọc kỹ toàn bộ đoạn văn bản, áp dụng các quy tắc ở trên, rồi trả lại **toàn bộ văn bản đã chú thích** ngay trong câu trả lời — giữ nguyên định dạng xuống dòng/markdown của bản gốc. Không tóm tắt, không chỉ liệt kê danh sách từ đã dịch riêng — người dùng cần thấy văn bản hoàn chỉnh để đọc liền mạch.

### File .txt, .md, hoặc các file text thuần khác

Đọc trực tiếp nội dung file, áp dụng quy tắc chú thích, rồi ghi ra một file mới cùng thư mục với hậu tố `_vi-gloss` trước phần đuôi file (ví dụ `bao-cao_vi-gloss.md`). Giữ nguyên toàn bộ cú pháp markdown/định dạng gốc.

### File .docx

Định dạng .docx không phải text thuần nên cần bóc tách/ghi lại bằng script `scripts/annotate_docx.py` (yêu cầu thư viện `python-docx` — cài bằng `pip install python-docx` nếu chưa có):

1. Trích văn bản theo từng đoạn (paragraph) ra file JSON trung gian:
   ```bash
   python scripts/annotate_docx.py extract "input.docx" "paragraphs.json"
   ```
2. Đọc file `paragraphs.json`, áp dụng quy tắc chú thích cho phần `text` của **từng đoạn**, giữ nguyên field `index`, rồi ghi đè lại đúng file JSON đó với `text` đã chú thích.
3. Ghi kết quả trở lại một bản sao .docx mới:
   ```bash
   python scripts/annotate_docx.py apply "input.docx" "paragraphs.json" "output_vi-gloss.docx"
   ```

Lưu ý: cách này giữ nguyên cấu trúc đoạn văn, font/cỡ chữ chính của mỗi đoạn, nhưng có thể làm mất định dạng in đậm/in nghiêng áp cho *từng từ riêng lẻ* bên trong đoạn (vì cả đoạn được ghi lại bằng một run duy nhất). Nếu người dùng cần giữ chính xác định dạng cấp-từ, báo trước cho họ biết giới hạn này.

## Khi không chắc

Nếu văn bản có từ vừa giống tiếng Anh vừa là từ mượn đã Việt hóa hoàn toàn (ví dụ: "internet", "email", "ok", "server" khi dùng như từ thông dụng hàng ngày), cân nhắc ngữ cảnh: nếu văn bản mang tính trang trọng/báo cáo và từ đó có thể gây khó hiểu cho người đọc phổ thông thì vẫn nên chú thích; nếu là văn nói thân mật và từ đã quá quen thuộc (như "internet", "email") thì có thể bỏ qua để tránh chú thích thừa làm rối văn bản. Khi phân vân, hỏi lại người dùng mức độ họ muốn chặt chẽ đến đâu thay vì tự đoán.
