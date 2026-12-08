# Student Manager

Ứng dụng quản lý sinh viên — DevOps Lab 5

**Version 1.0.0** — Phát triển bởi Nhóm A & Nhóm B

## Tính năng
- Quản lý thông tin sinh viên (Student Model)
- Thêm sinh viên mới (add_student)
- Tìm kiếm sinh viên theo tên hoặc mã (search_student)

## Cài đặt & Chạy

```bash
git clone https://github.com/NTCuong1806/devops-lab5-student-manager.git
cd devops-lab5-student-manager
python src/main.py
```

## Quy trình Git Flow đã áp dụng
- `main`: code ổn định (production)
- `develop`: nhánh tích hợp
- `feature/*`: mỗi tính năng một nhánh, merge vào `develop` qua Pull Request + Code Review
  - `feature/add-student` (Dev A) — PR #1
  - `feature/search-student` (Dev B) — PR #2
  - `feature/update-readme-a` / `feature/update-readme-b` — tạo và giải quyết merge conflict (PR #5, PR #3)

## Công nghệ
- Python 3.x
- Git & GitHub (Git Flow)

## Tác giả
- Dev A: NTCuong1806
- Dev B: LyThinh288 (Lý Đức Thịnh)
- DevOps Course — Bài 5
