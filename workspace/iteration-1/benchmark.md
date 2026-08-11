# Skill Benchmark: them-giai-ngu-cho-van-ban

**Model**: claude-sonnet-5
**Date**: 2026-08-11T09:28:28Z
**Evals**: 0, 1, 2 (1 run each per configuration)

## Summary

| Metric | With Skill | Without Skill | Delta |
|--------|------------|---------------|-------|
| Pass Rate | 100% ± 0% | 92% ± 14% | +0.08 |
| Time | 44.1s ± 24.0s | 50.9s ± 29.0s | -6.7s |
| Tokens | 34953 ± 3804 | 31037 ± 3593 | +3916 |

## Notes

- Eval 0 (chat text) không phân biệt được skill vs baseline — cả hai đều đạt 100% vì tác vụ này đủ đơn giản để model làm đúng ngay cả không có skill.
- Eval 1 (markdown) là eval phân biệt rõ nhất: bản without_skill vô tình bỏ mất từ "lại" đứng độc lập trong câu gốc khi chèn chú thích "retest (kiểm tra lại)" — vi phạm đúng nguyên tắc cốt lõi của skill là giữ nguyên 100% nội dung gốc.
- Eval 2 (docx) không phân biệt được skill vs baseline ở lần chạy này — cả hai đều tự tìm được cách đọc/ghi .docx bằng python-docx dù baseline không có script bundled sẵn.
- With-skill dùng nhiều token hơn (~+3900, ~+13%) nhưng không chậm hơn đáng kể.
- Chỉ chạy 1 run/cấu hình — số liệu mang tính tham khảo ban đầu, chưa đủ để kết luận chắc chắn.