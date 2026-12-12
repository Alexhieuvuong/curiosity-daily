## 📰 Business headlines

- **[Huang testimony angers US lawmakers despite vow to overhaul Nvidia's chip sales](https://www.bbc.co.uk/news/articles/cmglr31p7w87o?at_medium=RSS&at_campaign=rss)** — _BBC Business_
  Huang's testimony angers US lawmakers days after he admitted Nvidia's AI chips were smuggled into China, fueling national security concerns.
- **[Thai investors fetch $1.69B in dividends from Vietnamese companies](https://e.vnexpress.net/news/business/companies/thai-investors-fetch-1-69b-in-dividends-from-vietnamese-companies-5154944.html)** — _VnExpress International_
  Thai investors have collected $1.69 billion in dividends from five manufacturers on Vietnam's stock market over 14 years.
- **[UK economy stalls in October but overall growth robust](https://www.bbc.co.uk/news/articles/c34gnyrvexzpo?at_medium=RSS&at_campaign=rss)** — _BBC Business_
  The UK economy failed to grow in October, weaker than analysts expected, though overall growth remains robust.
- **[Oil price falls to lowest since August on US-Iran war peace hopes](https://www.bbc.co.uk/news/articles/c3vg2qy2v857o?at_medium=RSS&at_campaign=rss)** — _BBC Business_
  Benchmark oil prices fell to their lowest since August on hopes of easing Middle East hostilities.
- **[Ryanair and Jet2 hit by data breach on 575,000 passengers](https://www.bbc.co.uk/news/articles/cwgkl47djn35o?at_medium=RSS&at_campaign=rss)** — _BBC Business_
  Ryanair and Jet2 suffered a data breach affecting about 575,000 passengers' personal data.
- **[NHS contract with Palantir to cost three times original estimate](https://www.bbc.co.uk/news/articles/c8vg2eyxppw9o?at_medium=RSS&at_campaign=rss)** — _BBC Business_
  The NHS now expects to spend £570m on its Palantir contract, three times the original estimate.

---

# The Gantt Chart: Seeing Time, Dependencies, and Drift on One Page

> A schedule you can't see is a schedule you can't defend — the Gantt chart turns a list of tasks into a picture of when work happens and what waits on what.

## The idea in one minute

A Gantt chart is a bar chart that illustrates a project schedule [1]. It was designed and popularized by Henry Gantt around 1910–1915 [1]. Modern versions also show the dependency relationships between activities and the current schedule status [1]. The chart has two parts: a text-and-figures part (the activity list) and a graphics part (the bars) [4]. It gives a graphical overview of activities and direct insight into status relative to throughput time, dependencies, and progress [4]. The problem it solves is simple: a flat task list hides sequence and overlap, but a picture of bars against a calendar makes waiting, concurrency, and slippage visible at a glance.

## How it works

The structure is straightforward. Activities sit on the vertical axis and the duration of each activity runs along the horizontal axis [5]. Bars show activities and timelines; the chart can also show milestones, the critical path, and activities with or without float [5].

To build one:
1. List the activities (the vertical axis).
2. Estimate each activity's duration (the horizontal axis) — a common challenge is defining that duration [5].
3. Place dependencies between activities so the chart shows what must follow what [1].
4. Mark milestones and, where useful, the critical path and float [5].
5. Track status — many tools use color-coding, shading, or a numerical indicator to show percentage of completion per activity [5].

A key limitation: the Gantt chart does not indicate the actual effort put into an activity and is therefore not effective for calculating changes in the plan on its own; planning software handles the complex recalculation and "what-if" analysis [4].

**Illustrative:** A three-task plan — Design (4 days), Build (6 days), Test (3 days) — with Build waiting on Design and Test waiting on Build. Drawn as bars, Design occupies days 1–4, Build days 5–10, Test days 11–13. If Design slips by 2 days, the bars shift right and the finish moves from day 13 to day 15 — visible instantly, because the dependency chain is drawn, not buried in a list.

## In a real project

Gantt charts were employed on major infrastructure projects including the Hoover Dam and the Interstate highway system, and they continue to be important tools in project management and program management [2]. These were large, multi-activity efforts where seeing duration and sequence on a shared picture mattered — exactly the kind of coordination the chart was built to support. The sources do not give further detail on how the chart was used on those specific projects, so the takeaway is the confirmed fact: the technique was applied at infrastructure scale and endured as a core PM tool [2].

## Common mistakes

- **Treating bars as effort.** The chart shows duration, not the actual effort put into an activity, so teams misread a long bar as "lots of work" and misjudge resourcing [4].
- **Editing the picture instead of the plan.** Because the chart alone isn't effective for calculating changes, hand-shifting bars without software recalculation hides knock-on effects on dependencies [4].
- **Skipping dependencies and float.** A chart with bars but no dependency links or float can't reveal the critical path or which delays actually threaten the finish date [5].

## Use it on Monday

- Confirm every activity has a defined duration and at least its key dependencies drawn [5].
- Mark milestones and, where the tool allows, highlight the critical path and float [5].
- Turn on a completion indicator (color, shading, or %) so status is visible, not guessed [5].
- Use your planning software for "what-if" changes rather than manually dragging bars [4].
- Review the chart against actual progress weekly and re-baseline deliberately, not silently.

## Exam corner

A project manager builds a Gantt chart showing all activities as bars with durations, but a stakeholder asks which delays will push the final delivery date. The chart currently shows no dependency links or float. What is the BEST next step?

A. Add more color-coding to show percentage complete.
B. Add dependency relationships and identify the critical path and float.
C. Replace the Gantt chart with a text-based task list.
D. Shorten the longest bar to protect the finish date.

**Answer:** B — the chart can show dependencies, the critical path, and float [5], and without them the PM cannot tell which delays threaten the finish date.

## Sources

[1] [Gantt chart](https://en.wikipedia.org/wiki/Gantt_chart) — Wikipedia
[2] [Henry Gantt](https://en.wikipedia.org/wiki/Henry_Gantt) — Wikipedia
[3] [Gantt](https://en.wikipedia.org/wiki/Gantt) — Wikipedia
[4] [Gantt Chart (2019)](https://doi.org/10.4324/9781003022022-43) — academic paper
[5] [GANTT Charts (2018)](https://doi.org/10.1201/9781315178141-59) — academic paper

## Vocabulary Builder

1. **Gantt chart** — (noun, /ˈɡænt tʃɑːrt/) — a bar chart illustrating a project schedule, with activities on one axis and durations on the other. _Example: The Gantt chart made the overlap between testing and deployment obvious._
2. **dependency** — (noun, /dɪˈpɛndənsi/) — a relationship in which one activity must follow or wait on another. _Example: The dependency between design and build pushed the whole schedule right._
3. **milestone** — (noun, /ˈmaɪlstoʊn/) — a significant point or event in a project, often shown as a marker on the chart. _Example: We flagged the design sign-off as a milestone._
4. **critical path** — (noun, /ˈkrɪtɪkəl pæθ/) — the sequence of activities that determines the project's shortest possible duration. _Example: Any slip on the critical path delays delivery._
5. **float** — (noun, /floʊt/) — the amount of time an activity can be delayed without affecting the project finish. _Example: The report task has two days of float, so it can wait._
6. **baseline** — (noun, /ˈbeɪslaɪn/) — the approved version of the schedule against which progress is measured. _Example: We compare actual dates to the baseline each week._
7. **duration** — (noun, /dʊˈreɪʃən/) — the length of time an activity takes to complete. _Example: Defining duration accurately is a common Gantt chart challenge._
8. **throughput time** — (noun, /ˈθruːpʊt taɪm/) — the total time from start to finish of a process or project. _Example: The chart gives insight into status relative to throughput time._
9. **what-if analysis** — (noun, /ˈwʌt ɪf əˈnæləsɪs/) — testing alternative scenarios to see their effect on the plan. _Example: Planning software runs what-if analyses when a task slips._
10. **schedule status** — (noun, /ˈskɛdʒuːl ˈsteɪtəs/) — the current state of progress against the planned schedule. _Example: Color-coding shows schedule status at a glance._

---

# 🇻🇳 Bản tiếng Việt

## 📰 Tiêu đề kinh doanh

- **[Lời khai của Huang khiến các nhà lập pháp Mỹ phẫn nộ dù cam kết cải tổ hoạt động bán chip của Nvidia](https://www.bbc.co.uk/news/articles/cmglr31p7w87o?at_medium=RSS&at_campaign=rss)** — _BBC Business_
  Lời khai của Huang khiến các nhà lập pháp Mỹ phẫn nộ vài ngày sau khi ông thừa nhận chip AI của Nvidia bị buôn lậu vào Trung Quốc, làm dấy lên lo ngại về an ninh quốc gia.
- **[Các nhà đầu tư Thái Lan thu về 1,69 tỷ USD cổ tức từ các công ty Việt Nam](https://e.vnexpress.net/news/business/companies/thai-investors-fetch-1-69b-in-dividends-from-vietnamese-companies-5154944.html)** — _VnExpress International_
  Các nhà đầu tư Thái Lan đã thu về 1,69 tỷ USD cổ tức từ năm nhà sản xuất trên thị trường chứng khoán Việt Nam trong 14 năm qua.
- **[Kinh tế Anh đình trệ trong tháng 10 nhưng tăng trưởng tổng thể vẫn vững chắc](https://www.bbc.co.uk/news/articles/c34gnyrvexzpo?at_medium=RSS&at_campaign=rss)** — _BBC Business_
  Kinh tế Anh không tăng trưởng trong tháng 10, yếu hơn kỳ vọng của các nhà phân tích, dù tăng trưởng tổng thể vẫn vững chắc.
- **[Giá dầu giảm xuống mức thấp nhất kể từ tháng 8 nhờ hy vọng hòa bình trong chiến tranh Mỹ-Iran](https://www.bbc.co.uk/news/articles/c3vg2qy2v857o?at_medium=RSS&at_campaign=rss)** — _BBC Business_
  Giá dầu chuẩn giảm xuống mức thấp nhất kể từ tháng 8 nhờ hy vọng căng thẳng ở Trung Đông hạ nhiệt.
- **[Ryanair và Jet2 bị tấn công dữ liệu ảnh hưởng 575.000 hành khách](https://www.bbc.co.uk/news/articles/cwgkl47djn35o?at_medium=RSS&at_campaign=rss)** — _BBC Business_
  Ryanair và Jet2 bị tấn công dữ liệu ảnh hưởng đến dữ liệu cá nhân của khoảng 575.000 hành khách.
- **[Hợp đồng của NHS với Palantir sẽ tốn gấp ba lần ước tính ban đầu](https://www.bbc.co.uk/news/articles/c8vg2eyxppw9o?at_medium=RSS&at_campaign=rss)** — _BBC Business_
  NHS hiện dự kiến chi 570 triệu bảng cho hợp đồng với Palantir, gấp ba lần ước tính ban đầu.

---

# Biểu đồ Gantt: Nhìn thấy thời gian, sự phụ thuộc và độ trễ trên một trang

> Một lịch trình bạn không thể nhìn thấy là một lịch trình bạn không thể bảo vệ — biểu đồ Gantt biến một danh sách công việc thành một bức tranh về thời điểm công việc diễn ra và việc gì chờ đợi việc gì.

## Ý tưởng trong một phút

Biểu đồ Gantt là một biểu đồ thanh minh họa lịch trình dự án [1]. Nó được thiết kế và phổ biến bởi Henry Gantt vào khoảng 1910–1915 [1]. Các phiên bản hiện đại cũng hiển thị mối quan hệ phụ thuộc giữa các hoạt động và trạng thái lịch trình hiện tại [1]. Biểu đồ có hai phần: phần văn bản và số liệu (danh sách hoạt động) và phần đồ họa (các thanh) [4]. Nó cung cấp một cái nhìn tổng quan bằng đồ họa về các hoạt động và cái nhìn trực tiếp về trạng thái so với thời gian thông lượng, sự phụ thuộc và tiến độ [4]. Vấn đề nó giải quyết rất đơn giản: một danh sách công việc phẳng che giấu trình tự và sự chồng chéo, nhưng một bức tranh các thanh trên lịch giúp thấy rõ việc chờ đợi, tính đồng thời và sự trượt tiến độ ngay từ cái nhìn đầu tiên.

## Cách thức hoạt động

Cấu trúc rất đơn giản. Các hoạt động nằm trên trục tung và thời lượng của mỗi hoạt động chạy dọc theo trục hoành [5]. Các thanh hiển thị hoạt động và dòng thời gian; biểu đồ cũng có thể hiển thị các cột mốc (milestone), đường găng (critical path) và các hoạt động có hoặc không có dự phòng thời gian (float) [5].

Để xây dựng một biểu đồ:
1. Liệt kê các hoạt động (trục tung).
2. Ước tính thời lượng của mỗi hoạt động (trục hoành) — một thách thức phổ biến là xác định thời lượng đó [5].
3. Đặt các mối quan hệ phụ thuộc giữa các hoạt động để biểu đồ hiển thị việc gì phải theo sau việc gì [1].
4. Đánh dấu các cột mốc và, khi hữu ích, đường găng và dự phòng thời gian [5].
5. Theo dõi trạng thái — nhiều công cụ sử dụng mã màu, đổ bóng hoặc chỉ báo số để hiển thị phần trăm hoàn thành của mỗi hoạt động [5].

Một hạn chế chính: biểu đồ Gantt không chỉ ra nỗ lực thực tế đã bỏ vào một hoạt động và do đó không hiệu quả để tự tính toán các thay đổi trong kế hoạch; phần mềm lập kế hoạch xử lý việc tính toán lại phức tạp và phân tích "what-if" [4].

**Minh họa:** Một kế hoạch ba công việc — Thiết kế (4 ngày), Xây dựng (6 ngày), Kiểm thử (3 ngày) — với Xây dựng chờ Thiết kế và Kiểm thử chờ Xây dựng. Vẽ dưới dạng các thanh, Thiết kế chiếm ngày 1–4, Xây dựng ngày 5–10, Kiểm thử ngày 11–13. Nếu Thiết kế trượt 2 ngày, các thanh dịch sang phải và ngày hoàn thành chuyển từ ngày 13 sang ngày 15 — thấy ngay lập tức, vì chuỗi phụ thuộc được vẽ ra, không bị chôn vùi trong một danh sách.

## Trong một dự án thực tế

Biểu đồ Gantt đã được sử dụng trong các dự án cơ sở hạ tầng lớn bao gồm Đập Hoover và hệ thống đường cao tốc Interstate, và chúng tiếp tục là công cụ quan trọng trong quản lý dự án và quản lý chương trình [2]. Đây là những nỗ lực lớn, nhiều hoạt động, nơi việc nhìn thấy thời lượng và trình tự trên một bức tranh chung rất quan trọng — đúng kiểu phối hợp mà biểu đồ được tạo ra để hỗ trợ. Các nguồn không cung cấp thêm chi tiết về cách biểu đồ được sử dụng trong các dự án cụ thể đó, vì vậy điểm mấu chốt là sự thật đã được xác nhận: kỹ thuật này đã được áp dụng ở quy mô cơ sở hạ tầng và tồn tại như một công cụ quản lý dự án cốt lõi [2].

## Những sai lầm phổ biến

- **Coi các thanh là nỗ lực.** Biểu đồ hiển thị thời lượng, không phải nỗ lực thực tế bỏ vào một hoạt động, vì vậy các nhóm đọc nhầm một thanh dài là "nhiều việc" và đánh giá sai nguồn lực [4].
- **Chỉnh sửa bức tranh thay vì kế hoạch.** Vì biểu đồ một mình không hiệu quả để tính toán các thay đổi, việc tự tay dịch chuyển các thanh mà không tính toán lại bằng phần mềm sẽ che giấu các tác động dây chuyền lên sự phụ thuộc [4].
- **Bỏ qua sự phụ thuộc và dự phòng thời gian.** Một biểu đồ có các thanh nhưng không có liên kết phụ thuộc hoặc dự phòng thời gian không thể tiết lộ đường găng hoặc những chậm trễ nào thực sự đe dọa ngày hoàn thành [5].

## Áp dụng vào thứ Hai

- Xác nhận mỗi hoạt động có thời lượng được xác định và ít nhất các mối quan hệ phụ thuộc chính được vẽ ra [5].
- Đánh dấu các cột mốc và, khi công cụ cho phép, làm nổi bật đường găng và dự phòng thời gian [5].
- Bật chỉ báo hoàn thành (màu sắc, đổ bóng hoặc %) để trạng thái được thấy rõ, không phải đoán [5].
- Sử dụng phần mềm lập kế hoạch của bạn cho các thay đổi "what-if" thay vì kéo các thanh bằng tay [4].
- Xem xét biểu đồ so với tiến độ thực tế hàng tuần và thiết lập lại đường cơ sở (re-baseline) một cách có chủ đích, không âm thầm.

## Góc bài thi

Một nhà quản lý dự án xây dựng biểu đồ Gantt hiển thị tất cả các hoạt động dưới dạng các thanh với thời lượng, nhưng một bên liên quan hỏi những chậm trễ nào sẽ đẩy ngày giao hàng cuối cùng. Biểu đồ hiện không hiển thị liên kết phụ thuộc hoặc dự phòng thời gian. Bước tiếp theo TỐT NHẤT là gì?

A. Thêm nhiều mã màu hơn để hiển thị phần trăm hoàn thành.
B. Thêm các mối quan hệ phụ thuộc và xác định đường găng và dự phòng thời gian.
C. Thay thế biểu đồ Gantt bằng một danh sách công việc dạng văn bản.
D. Rút ngắn thanh dài nhất để bảo vệ ngày hoàn thành.

**Đáp án:** B — biểu đồ có thể hiển thị sự phụ thuộc, đường găng và dự phòng thời gian [5], và nếu không có chúng thì nhà quản lý dự án không thể biết những chậm trễ nào đe dọa ngày hoàn thành.

---
*Business Daily · 2026-12-12 · grounded & fact-checked · deepseek-chat*
