# ⚡ iPhone Duo — Quick Prompts Library (Prod · Design · Dev · QA)

Bộ prompt dùng nhanh hằng ngày cho team đang trong quá trình thiết kế và code
iPhone Duo. Chỉ cần nạp đúng **Role Pack** tương ứng (thay vì nạp cả file mega
prompt 112 KB), đính kèm ảnh chụp / Figma / code, rồi copy prompt bên dưới.

| Vai trò | Pack nên nạp |
|---|---|
| **Cả 3 bên (Triad)** | [`prompts/triad-kickoff-pack.md`](./triad-kickoff-pack.md) |
| **Product (PM/PO)** | [`prompts/pm-pack.md`](./pm-pack.md) |
| **Design (UX/UI)** | [`prompts/design-pack.md`](./design-pack.md) |
| **Engineering (Dev)** | [`prompts/dev-pack.md`](./dev-pack.md) |
| **QA** | [`prompts/qa-pack.md`](./qa-pack.md) |

---

## 🤝 Triad Prompts (Prod × Design × Dev)

### 1. Tạo Unified Screen Transformation Spec cho 1 màn hình trong sprint
> **Đính kèm**: 1–2 ảnh chụp màn hình hiện tại (hoặc Figma export) + tên file/stack code nếu có.

```text
[Triad Mode]
Hãy lập Unified Screen Transformation Spec (theo screen-spec-template.md) cho màn hình [Tên màn hình] của app [Tên app - Category].
- UI Stack hiện tại: [SwiftUI / UIKit / Hybrid WKWebView / React Native / Flutter].
- Mục tiêu sprint này: [Phase A Launch-Ready / Phase B Split View / Phase C Pose UX].
Hãy điền đầy đủ cả 4 phần (Product, Design 5 Poses + Vertical Rail, Dev API/State/Telemetry, QA Checklist) bằng tiếng Việt.
```

### 2. Chạy Pre-Code Critique trước khi Dev bắt tay implement
> **Đính kèm**: Frame Figma Outer + Inner (và/hoặc spec hiện tại).

```text
[Triad Mode]
Team chuẩn bị bắt tay vào code màn hình [Tên màn hình]. Hãy review nhanh thiết kế đính kèm ở cả 3 góc nhìn:
1. Product: Có mất tính năng nào giữa Outer và Inner không? Outer có giải quyết tốt tác vụ 3 giây không?
2. Design: Vertical Side Rail (icon, priority, overflow), vùng tránh nếp gấp (fold zone), và số cột grid đã chuẩn chưa?
3. Dev: Có điểm nào dễ gây technical debt, đụng custom component, hoặc mất state khi gập/mở máy không?
Liệt kê rõ các điểm 🔴 cần chốt ngay trước khi code.
```

---

## 📊 Product Prompts (PM / PO)

### 3. Audit toàn bộ app từ screenshots (Phase 1)
> **Đính kèm**: 5–8 ảnh chụp các màn hình chính (nên có cả dọc & ngang).

```text
[PM Mode]
Hãy chạy Phase 1 App Audit cho bộ screenshots đính kèm của app [Tên app].
- Tự động xác định app category và tập trung vào Top 3 Duo Concerns.
- Phân loại rõ 🔴 Breaking / 🟡 Suboptimal / 🟢 Compatible theo audit-report-template.md.
- Đề xuất Top 3 "Wow Factor" và các câu hỏi kỹ thuật cần hỏi Tech Lead trước khi viết PRD.
```

### 4. Sinh Draft PRD + Rollout & KPIs (Phase 2)
```text
[PM Mode]
Dựa trên kết quả Phase 1 Audit ở trên, hãy viết Draft PRD theo prd-template.md.
Bổ sung rõ:
- Kế hoạch Feature Flag rollout cho Phase A vs Phase B.
- Danh sách Telemetry events cần tracking để đo lường Outer vs Inner adoption và tỉ lệ chạm Overflow trên Vertical Rail.
```

### 5. Tách User Stories theo MoSCoW & Roadmap Phase A / B / C (Phase 3–4)
```text
[PM Mode]
Từ PRD trên, hãy chọn và tùy chỉnh User Stories từ user-stories-catalog.md theo khung MoSCoW, sau đó chia thành Roadmap 3 phase (Phase A Launch-Ready / Phase B Fast-Follow / Phase C Delight) kèm ước lượng S/M/L và dependencies giữa Design – Dev – QA.
```

---

## 🎨 Design Prompts (UX / UI)

### 6. Audit Vertical Side Rail & Iconography
> **Đính kèm**: Ảnh màn hình có Tab Bar, Toolbar, FAB hoặc Sticky CTA.

```text
[Design Mode]
Hãy audit toàn bộ hệ thống điều hướng và nút bấm của màn hình đính kèm khi chuyển sang Vertical Side Rail trên iPhone Duo:
1. Map lại từng item Tab Bar & Toolbar (ưu tiên từ trên xuống dưới: required vs optional overflow ⋯).
2. Chỉ ra các icon nào KHÔNG thể hiểu nếu bỏ text label và gợi ý SF Symbol thay thế.
3. Đề xuất chiến lược Bar Compression (Navigation-focused hay Task-focused).
4. Kiểm tra xung đột vị trí với FAB / Sticky bottom CTA / Bottom Sheet.
```

### 7. Thiết kế chuyển đổi Layout cho 5 Poses
> **Đính kèm**: Frame Figma bản iPhone chuẩn hiện tại.

```text
[Design Mode]
Màn hình [Tên màn hình] hiện đang dùng layout [Push Navigation / 1-column Feed / 3-column Grid / Full-screen Video].
Hãy đề xuất bản thiết kế chuyển đổi cho đủ 5 poses của iPhone Duo (Closed Outer, Open Flat, Book, Laptop, Tent):
- Vẽ sơ đồ Before → After rõ ràng.
- Ghi chú cụ thể max-width, số cột chẵn khi gập, trạng thái Detail Placeholder (nếu dùng Split View), và các vùng tránh nếp gấp / Inner Camera.
```

---

## 💻 Engineering Prompts (Dev — Active Coding)

### 8. Review PR hoặc File Code (SwiftUI / UIKit) cho iPhone Duo
> **Đính kèm**: Paste code hoặc `git diff` của PR.

```text
[Dev Mode]
Team đang code tính năng cho iPhone Duo. Hãy review đoạn code / PR diff đính kèm (stack: [SwiftUI / UIKit]) và bắt mọi lỗi tiềm ẩn:
- Hardcoded width / UIScreen.main.bounds / khóa orientation portrait.
- Lỗi safe area / ignoresSafeArea() có nguy cơ đè lên fold zone hoặc Vertical Side Rail.
- Lưới cột lẻ (odd columns) bị cắt đôi khi gập máy.
- Thiếu visibilityPriority cho toolbar hoặc tab item chỉ có text.
- Mất state (scroll, form input, selected item, media) hoặc gọi lại API / Face ID khi đổi horizontalSizeClass.
Đề xuất đoạn code sửa cụ thể (drop-in fix) cho từng lỗi tìm được.
```

### 9. Migrate 1 màn hình từ Push Navigation sang Split View / Arrangement View
> **Đính kèm**: Code hiện tại của List + Detail View/ViewController.

```text
[Dev Mode]
Hãy hướng dẫn migrate màn hình đính kèm từ [NavigationStack / UINavigationController] sang [NavigationSplitView / UISplitViewController / ArrangementView]:
1. Giữ nguyên deep link và hành vi Push khi máy đóng (Outer compact).
2. Hiển thị 2 pane song song khi máy mở (Inner regular) kèm Empty Placeholder state.
3. Đảm bảo State Persistence Contract khi người dùng đang xem Detail rồi gập/mở máy liên tục.
4. Viết kèm đoạn #Preview (SwiftUI) hoặc test setup để kiểm tra nhanh cả Outer và Inner.
```

### 10. Audit màn hình Hybrid / Cross-Platform (WKWebView / React Native / Flutter)
> **Đính kèm**: Code màn hình hybrid hoặc cầu nối native wrapper.

```text
[Dev Mode]
Màn hình [Tên màn hình] trong app Native iOS của team đang nhúng [WKWebView / React Native / Flutter].
Hãy rà soát các rủi ro đặc thù trên iPhone Duo (dynamic window resize, safe area / fold insets, orientation lock, tương tác với Vertical Side Rail native) và đề xuất giải pháp khắc phục tối thiểu rủi ro nhất cho Phase A.
```

### 11. Triage kết quả `duo_code_audit.py` thành danh sách Refactor Tickets
> **Đính kèm**: File báo cáo Markdown sinh ra từ `python3 scripts/duo_code_audit.py /path/to/repo`.

```text
[Dev Mode]
Đây là báo cáo quét tự động từ duo_code_audit.py trên codebase thực tế của team.
Hãy:
1. Nhóm các lỗi theo module/màn hình ưu tiên cao nhất cho Phase A (Launch-Ready) vs Phase B.
2. Đề xuất kế hoạch tách thành các PR nhỏ, an toàn, ít xung đột nhất (ước lượng effort S/M/L).
3. Liệt kê các event Telemetry tối thiểu (theo analytics-tracking-plan.md) cần gắn kèm trong đợt refactor này.
```

---

## 🧪 QA Prompts

### 12. Tạo Test Plan cho 1 PR / Màn hình vừa code xong
> **Đính kèm**: Mô tả PR hoặc Screen Transformation Spec.

```text
[QA Mode]
Dựa trên PR / Spec của màn hình [Tên màn hình], hãy tạo bảng Test Plan thực chiến cho QA theo qa-testing-guide.md:
- Pose Matrix (Closed Portrait/Landscape, Open Flat, Book, Laptop, Tent).
- Transition Stress Test (đóng/mở khi đang scroll, đang nhập form, đang mở sheet, đang phát media, gập/mở nhanh 10 lần).
- Accessibility (VoiceOver theo thứ tự Vertical Rail, Dynamic Type AX3, Reduced Motion).
- Edge Cases (Split View đa nhiệm với app khác, Dark Mode, nhận notification lúc đang mở máy).
```

### 13. Triage danh sách Bug tìm thấy trên iPhone Duo Simulator
> **Đính kèm**: Danh sách mô tả bug hoặc ảnh lỗi.

```text
[QA Mode]
Hãy phân loại danh sách bug iPhone Duo bên dưới theo mức độ 🔴 Blocking Launch (Phase A) / 🟡 Fix in Phase B / 🟢 Minor, giải thích rõ nguyên nhân theo Apple HIG và gợi ý hướng fix nhanh cho Dev.
```
