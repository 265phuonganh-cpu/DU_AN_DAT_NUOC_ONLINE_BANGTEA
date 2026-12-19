# Quy ước Git & Jira – Nhóm 10 (Băng Tea)

## 1. Tên nhánh
Cú pháp: `<loại>/CNPMNHOM10-<số>-<mô-tả-không-dấu>`

| Tiền tố | Dùng khi | Ví dụ |
|---|---|---|
| feature/ | Thêm chức năng mới | feature/CNPMNHOM10-41-dang-nhap |
| docs/ | Viết tài liệu | docs/CNPMNHOM10-93-readme |
| test/ | Viết test | test/CNPMNHOM10-155-test-auth |
| fix/ | Sửa lỗi | fix/CNPMNHOM10-164-sua-loi-nghiem-thu |
| chore/ | Dọn dẹp, cấu hình | chore/CNPMNHOM10-39-don-dep-repo |

## 2. Tên commit
Cú pháp: `<loại>(CNPMNHOM10-<số>): <việc đã làm ngắn gọn>`

| Loại | Ý nghĩa | Ví dụ |
|---|---|---|
| feat | Thêm tính năng | feat(CNPMNHOM10-41): them dang nhap |
| fix | Sửa lỗi | fix(CNPMNHOM10-95): sua loi cong don gio hang |
| docs | Tài liệu | docs(CNPMNHOM10-94): luu quy uoc git |
| test | Test | test(CNPMNHOM10-155): them test dang ky |
| chore | Việc phụ | chore(CNPMNHOM10-39): don dep repo |
| refactor | Viết lại code, không đổi hành vi | refactor(CNPMNHOM10-52): tach ham tinh gia |

## 3. Nguyên tắc
- 1 PR = 1 task Jira; không gom nhiều task.
- Không push thẳng lên `main`.
- Mỗi sáng: chạy `git switch main` rồi `git pull` trước khi tạo nhánh mới.
- Cấm commit: `.env`, `venv/`, `.venv/`, `*.db`, `*.sqlite3`, `__pycache__/`, `.DS_Store`, mật khẩu thật.

## 4. Definition of Ready (trước khi làm)
Task có mô tả rõ, người phụ trách rõ, đã ước lượng Story Point, PR phụ thuộc đã merge vào main.

## 5. Definition of Done (trước khi Done)
Chạy thử đạt trên máy reviewer, có test tự động hoặc bước kiểm tra tay trong PR, đã điền PR Template,
đã Approve và Squash-merge, đã xóa nhánh phụ, Jira kéo sang Done và Log work.

## 6. Quy trình 8 bước cho mỗi task
1. Kéo task sang In Progress trên Jira.
2. `git switch main` rồi `git pull`.
3. Tạo nhánh đúng chuẩn.
4. Làm việc (code hoặc viết tài liệu).
5. Commit đúng chuẩn.
6. Push và mở Pull Request.
7. Reviewer (Phương Anh) kiểm tra và Approve.
8. Squash-merge, xóa nhánh, Jira sang Done.

## 7. Nhịp họp
Daily standup 10 phút mỗi sáng (hôm qua làm gì, hôm nay làm gì, vướng gì); cuối Sprint họp Demo và Retro 20 đến 30 phút.