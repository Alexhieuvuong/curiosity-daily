## 📰 Business headlines

- **[Vietnam shifts toward higher-value electronics manufacturing: DigiKey executive](https://e.vnexpress.net/news/business/vietnam-shifts-toward-higher-value-electronics-manufacturing-digikey-executive-5153592.html)** — _VnExpress International_
  Vietnam is moving beyond cost-competitive manufacturing as research and higher-value electronics production expand, per a DigiKey executive.
- **[Ho Chi Minh City's budget revenue tops $31B in 11 months](https://e.vnexpress.net/infographics/business/ho-chi-minh-citys-budget-revenue-tops-31b-in-11-months-5153431.html)** — _VnExpress International_
  Ho Chi Minh City exceeded its annual revenue target and drew foreign direct investment nearly twice its goal in 11 months.
- **[Elon Musk's Tesla and SpaceX call off talks over mega-merger](https://www.bbc.co.uk/news/articles/cmq5v9qpz638o?at_medium=RSS&at_campaign=rss)** — _BBC Business_
  Tesla and SpaceX called off merger talks that would have marked one of the largest mergers in history.
- **[Microsoft’s president says deploying AI to crack encryption should be ‘off limits’](https://www.businessinsider.com/microsofts-brad-smith-ai-safety-break-encryption-2026-12)** — _Business Insider_
  Microsoft's president wants limits on AI tools that break encryption as the NSA accelerates post-quantum upgrades.
- **[Accenture dismisses Americas CEO John Walsh over undisclosed employee relationship](https://e.vnexpress.net/news/business/companies/accenture-dismisses-americas-ceo-john-walsh-over-undisclosed-employee-relationship-5153532.html)** — _VnExpress International_
  Accenture fired its Americas CEO after an outside review found an undisclosed personal relationship with an employee.
- **[New 23-hour-a-day Wall Street trading kicks off](https://www.bbc.co.uk/news/articles/cm7025epy6n3o?at_medium=RSS&at_campaign=rss)** — _BBC Business_
  New 23-hour-a-day Wall Street trading lets investors in key Asian hubs trade US shares during their working day.

---

# The Channel Tunnel: Managing Two Fronts, One Fixed Date

> A megaproject that had to finish from both ends at once — and meet in the middle — is the clearest lesson you'll ever get in schedule logic, interfaces, and the cost of a fixed target.

## The idea in one minute
The Channel Tunnel is a 50.46 km railway tunnel beneath the English Channel, connecting Folkestone in the UK with Coquelles in France, opened in 1994 [1]. It has the longest underwater section of any tunnel in the world at 37.9 km, reaching 75 m below sea level and running on average 45 m below the seabed [1]. The modern project was initiated by Eurotunnel in 1988 and completed in 1994 at a final cost of £4.65 billion (about £9.8 billion in 2025 terms) [1]. For a project manager, it is a textbook case of **concurrent construction from two ends**, where the schedule, the survey control, and the interface between two national teams all had to converge on a single breakthrough point [4]. The PM lesson: when work is split across parallel fronts, you manage the *interface* as hard as the work itself.

## How it works
A tunnel built from both ends is a **parallel-activity network** with a mandatory convergence milestone — the breakthrough. Three PM mechanics matter:

1. **The schedule is a merge, not a sum.** Each front (UK side, French side) runs its own activities, but the project finish is set by the *later* of the two breakthrough dates. This is a classic **merge path** — the longest path through the network, and the true driver of the end date.
2. **Survey control is a dependency.** The two bores must meet within tolerance, so survey control and junctioning procedures are planned activities, not afterthoughts [4].
3. **Logistics is a constraint, not overhead.** The academic account stresses that the magnitude and complexity of the task — especially logistics and surveying — is what made the achievements remarkable [4].

**Illustrative:** Suppose the UK front needs 900 days of tunnelling and the French front needs 960 days, and both must finish before the breakthrough milestone. The merge path is 960 days, not the average of 930. If the French front slips 30 days, the whole breakthrough slips 30 days — even though the UK front has 60 days of **float**. That float is worthless to the project finish; only the merge path controls it.

## In a real project
The Channel Tunnel's construction programme was built around the twin-bore system and the Marine Service Tunnel, with tunnel boring machine operation, survey control, and carefully planned breakthrough and junctioning procedures [4]. The project ran from initiation by Eurotunnel in 1988 to completion in 1994 [1]. The engineering result is undeniable — at opening it was by far the longest tunnel in Europe, later surpassed only by the Gotthard Base Tunnel [1]. But the sources also record the other side of the ledger: several economic assessments found only a limited positive economic impact on the British economy, and the tunnel has seen service disruptions from technical faults, fires, severe weather, and unauthorised access by migrants near Calais [1]. For a PM, the takeaway is that delivering the asset on a fixed date and budget is one success criterion; realizing the *benefits* is a separate one that the project team does not fully control.

## Common mistakes
- **Averaging the two fronts.** Teams report "we're on track" because the fast side is ahead, ignoring that the slow side sets the finish. Consequence: a late surprise at the merge milestone.
- **Treating survey/interface control as a detail.** When two teams build toward each other, misalignment is a schedule-killer; junctioning must be a planned, resourced activity [4].
- **Confusing delivery with benefit.** The tunnel opened, but economic assessments found limited positive impact [1] — a reminder to define benefit-realization separately from the project baseline.

## Use it on Monday
- Map your parallel workstreams and mark the **merge milestone** — the single point where they must converge. That path, not the average, is your finish date.
- List every **interface** (shared data, handoffs, physical junctions) and assign an owner and a control method, as with survey control on the tunnel [4].
- Check **float** on each front; remember float off the merge path does not protect the end date.
- Separate your **delivery baseline** (scope, cost, schedule) from your **benefits register**, and report them separately.
- Log external risks (weather, access, security) that can disrupt operations even after handover [1].

## Exam corner
A megaproject is built from two ends toward a central breakthrough milestone. The UK front has 60 days of float; the French front is on the merge path. The French team reports a 30-day delay. What is the correct impact on the project finish date?
A. No impact, because the UK front has float to absorb it.
B. A 15-day delay, because the two fronts share the slip.
C. A 30-day delay, because the French front is on the merge path.
D. No impact until the delay exceeds the UK float.

**Answer:** C — the merge path (longest path) controls the project finish, so a delay on it passes directly to the end date; float on the other front is irrelevant to the finish.

## Sources

[1] [Channel Tunnel](https://en.wikipedia.org/wiki/Channel_Tunnel) — Wikipedia
[2] [Chesapeake Bay Bridge–Tunnel](https://en.wikipedia.org/wiki/Chesapeake_Bay_Bridge%E2%80%93Tunnel) — Wikipedia
[3] [Seikan Tunnel](https://en.wikipedia.org/wiki/Seikan_Tunnel) — Wikipedia
[4] [The Channel Tunnel: Construction and the Marine Service Tunnel Breakthrough (2000)](http://search.informit.com.au/documentSummary;dn=520287863655884;res=IELENG;subject=Engineering) — academic paper
[5] [Analysis and optimization of mutual influence of single channel tunnel construction blasting (2017)](https://doi.org/10.21595/vp.2017.18464) — academic paper

## Vocabulary Builder
1. **merge path** — (noun, /mɜːrdʒ pæθ/) — the longest sequence of dependent activities that sets the project finish when parallel fronts converge. _Example: The French front was on the merge path, so its slip moved the breakthrough date._
2. **breakthrough milestone** — (noun, /ˈbreɪkθruː ˈmaɪlstəʊn/) — the planned point where two independently built sections meet. _Example: Survey control was planned so the breakthrough milestone landed within tolerance._
3. **float** — (noun, /fləʊt/) — the amount of time an activity can slip without delaying the project finish. _Example: The UK front had 60 days of float, but it did not protect the end date._
4. **interface** — (noun, /ˈɪntəfeɪs/) — a point where two workstreams, teams, or systems must connect or hand off. _Example: We assigned an owner to every interface between the two construction teams._
5. **baseline** — (noun, /ˈbeɪslaɪn/) — the approved version of scope, cost, and schedule used to measure performance. _Example: The £4.65 billion figure became the cost baseline against which variance was tracked._
6. **benefit realization** — (noun, /ˈbenɪfɪt ˌriːəlaɪˈzeɪʃən/) — the process of confirming that expected benefits actually materialize after delivery. _Example: Benefit realization was limited despite the tunnel opening on time._
7. **concurrent construction** — (noun, /kənˈkʌrənt kənˈstrʌkʃən/) — building multiple sections in parallel to compress the schedule. _Example: Concurrent construction from both coasts shortened the overall programme._
8. **survey control** — (noun, /ˈsɜːrveɪ kənˈtrəʊl/) — the measurement system that keeps independently built sections aligned. _Example: Survey control was critical to junctioning the two bores accurately._
9. **variance** — (noun, /ˈveəriəns/) — the difference between planned and actual performance. _Example: Cost variance was reported monthly against the baseline._
10. **handover** — (noun, /ˈhændəʊvə/) — the transfer of a completed asset to its operating owner. _Example: After handover, Getlink operated the tunnel and managed service disruptions._

---

# 🇻🇳 Bản tiếng Việt

## 📰 Tiêu đề kinh doanh

- **[Việt Nam chuyển dịch sang sản xuất điện tử giá trị cao hơn: lãnh đạo DigiKey](https://e.vnexpress.net/news/business/vietnam-shifts-toward-higher-value-electronics-manufacturing-digikey-executive-5153592.html)** — _VnExpress International_
  Việt Nam đang vượt ra khỏi mô hình sản xuất cạnh tranh bằng chi phí khi hoạt động nghiên cứu và sản xuất điện tử giá trị cao hơn mở rộng, theo một lãnh đạo của DigiKey.
- **[Thu ngân sách TP.HCM vượt 31 tỷ USD trong 11 tháng](https://e.vnexpress.net/infographics/business/ho-chi-minh-citys-budget-revenue-tops-31b-in-11-months-5153431.html)** — _VnExpress International_
  TP.HCM đã vượt mục tiêu thu ngân sách cả năm và thu hút vốn đầu tư trực tiếp nước ngoài gần gấp đôi kế hoạch trong 11 tháng.
- **[Tesla và SpaceX của Elon Musk dừng đàm phán về thương vụ sáp nhập khổng lồ](https://www.bbc.co.uk/news/articles/cmq5v9qpz638o?at_medium=RSS&at_campaign=rss)** — _BBC Business_
  Tesla và SpaceX đã dừng đàm phán sáp nhập — thương vụ lẽ ra sẽ là một trong những vụ sáp nhập lớn nhất lịch sử.
- **[Chủ tịch Microsoft nói rằng dùng AI để phá mã hóa nên là điều "cấm tuyệt đối"](https://www.businessinsider.com/microsofts-brad-smith-ai-safety-break-encryption-2026-12)** — _Business Insider_
  Chủ tịch Microsoft muốn đặt giới hạn cho các công cụ AI có khả năng phá mã hóa, trong bối cảnh NSA đẩy nhanh việc nâng cấp lên hệ mật mã hậu lượng tử.
- **[Accenture sa thải CEO khu vực châu Mỹ John Walsh vì quan hệ với nhân viên không được công bố](https://e.vnexpress.net/news/business/companies/accenture-dismisses-americas-ceo-john-walsh-over-undisclosed-employee-relationship-5153532.html)** — _VnExpress International_
  Accenture đã sa thải CEO khu vực châu Mỹ sau khi một cuộc rà soát độc lập phát hiện mối quan hệ cá nhân không được công bố với một nhân viên.
- **[Phiên giao dịch 23 giờ/ngày mới của Phố Wall chính thức khởi động](https://www.bbc.co.uk/news/articles/cm7025epy6n3o?at_medium=RSS&at_campaign=rss)** — _BBC Business_
  Phiên giao dịch 23 giờ/ngày mới của Phố Wall cho phép nhà đầu tư tại các trung tâm châu Á chủ chốt giao dịch cổ phiếu Mỹ ngay trong giờ làm việc của họ.

---

# Đường hầm Channel: Quản lý hai mũi thi công, một mốc thời gian cố định

> Một siêu dự án phải hoàn thành từ cả hai đầu cùng lúc — và gặp nhau ở giữa — là bài học rõ ràng nhất mà bạn từng có về logic tiến độ, giao diện và cái giá của một mục tiêu cố định.

## Ý tưởng trong một phút
Đường hầm Channel là một đường hầm đường sắt dài 50,46 km dưới eo biển Manche, nối Folkestone của Anh với Coquelles của Pháp, khánh thành năm 1994 [1]. Đây là đường hầm có đoạn ngầm dưới nước dài nhất thế giới với 37,9 km, xuống sâu 75 m dưới mực nước biển và chạy trung bình 45 m dưới đáy biển [1]. Dự án hiện đại được Eurotunnel khởi xướng năm 1988 và hoàn thành năm 1994 với tổng chi phí cuối cùng là 4,65 tỷ bảng Anh (khoảng 9,8 tỷ bảng Anh theo giá trị năm 2025) [1]. Với một nhà quản lý dự án, đây là trường hợp kinh điển của việc **thi công đồng thời từ hai đầu**, trong đó tiến độ, công tác trắc địa kiểm soát và giao diện giữa hai đội ngũ quốc gia đều phải hội tụ về một điểm đột phá duy nhất [4]. Bài học quản lý dự án: khi công việc được chia thành các mũi thi công song song, bạn phải quản lý *giao diện* chặt chẽ không kém gì bản thân công việc.

## Cách thức vận hành
Một đường hầm được xây từ hai đầu là một **mạng hoạt động song song** với một mốc hội tụ bắt buộc — điểm đột phá. Có ba cơ chế quản lý dự án quan trọng:

1. **Tiến độ là một điểm hợp lưu, không phải một phép cộng.** Mỗi mũi thi công (phía Anh, phía Pháp) vận hành các hoạt động riêng, nhưng thời điểm kết thúc dự án được quyết định bởi ngày đột phá *muộn hơn* trong hai ngày. Đây là một **đường hợp lưu (merge path)** kinh điển — đường dài nhất xuyên qua mạng, và là yếu tố thực sự chi phối ngày kết thúc.
2. **Công tác trắc địa kiểm soát là một phụ thuộc.** Hai đường hầm phải gặp nhau trong phạm vi dung sai, nên công tác trắc địa kiểm soát và các quy trình nối thông là những hoạt động được lập kế hoạch, không phải chuyện nghĩ sau mới tới [4].
3. **Hậu cần là một ràng buộc, không phải chi phí phụ.** Các tài liệu học thuật nhấn mạnh rằng quy mô và độ phức tạp của nhiệm vụ — đặc biệt là hậu cần và trắc địa — chính là điều khiến những thành tựu này trở nên đáng nể [4].

**Minh họa:** Giả sử mũi thi công phía Anh cần 900 ngày đào hầm và mũi phía Pháp cần 960 ngày, và cả hai đều phải hoàn thành trước mốc đột phá. Đường hợp lưu là 960 ngày, không phải mức trung bình 930. Nếu mũi phía Pháp trễ 30 ngày, toàn bộ điểm đột phá trễ 30 ngày — dù mũi phía Anh có 60 ngày **dự trữ thời gian (float)**. Khoản dự trữ đó vô nghĩa với thời điểm kết thúc dự án; chỉ đường hợp lưu mới chi phối nó.

## Trong một dự án thực tế
Chương trình thi công đường hầm Channel được xây dựng quanh hệ thống hai đường hầm và Đường hầm Dịch vụ Biển, với việc vận hành máy khoan hầm (tunnel boring machine), công tác trắc địa kiểm soát, và các quy trình đột phá và nối thông được lập kế hoạch kỹ lưỡng [4]. Dự án kéo dài từ khi Eurotunnel khởi xướng năm 1988 đến khi hoàn thành năm 1994 [1]. Kết quả kỹ thuật là không thể phủ nhận — khi khánh thành, đây là đường hầm dài nhất châu Âu tính đến thời điểm đó, về sau chỉ bị vượt qua bởi Đường hầm Nền Gotthard [1]. Nhưng các nguồn tài liệu cũng ghi lại mặt còn lại của bảng cân đối: một số đánh giá kinh tế chỉ tìm thấy tác động kinh tế tích cực hạn chế đối với nền kinh tế Anh, và đường hầm đã từng bị gián đoạn vận hành do lỗi kỹ thuật, hỏa hoạn, thời tiết khắc nghiệt và việc người di cư xâm nhập trái phép gần Calais [1]. Với một nhà quản lý dự án, bài học là bàn giao tài sản đúng mốc thời gian và ngân sách cố định chỉ là một tiêu chí thành công; việc hiện thực hóa *lợi ích* là một tiêu chí riêng mà đội ngũ dự án không hoàn toàn kiểm soát được.

## Những sai lầm thường gặp
- **Lấy trung bình hai mũi thi công.** Các đội báo cáo "chúng ta đúng tiến độ" vì phía nhanh đang dẫn trước, mà bỏ qua việc phía chậm mới quyết định thời điểm kết thúc. Hệ quả: một cú bất ngờ trễ hẹn tại mốc hợp lưu.
- **Coi công tác trắc địa/kiểm soát giao diện là chi tiết nhỏ.** Khi hai đội cùng xây hướng về nhau, lệch trục là kẻ giết tiến độ; việc nối thông phải là một hoạt động được lập kế hoạch và bố trí nguồn lực [4].
- **Nhầm lẫn giữa bàn giao và lợi ích.** Đường hầm đã khánh thành, nhưng các đánh giá kinh tế chỉ tìm thấy tác động tích cực hạn chế [1] — một lời nhắc nhở rằng cần định nghĩa việc hiện thực hóa lợi ích tách biệt với đường cơ sở dự án.

## Áp dụng ngay thứ Hai
- Vẽ sơ đồ các luồng công việc song song của bạn và đánh dấu **mốc hợp lưu** — điểm duy nhất mà chúng phải hội tụ. Đường đó, chứ không phải mức trung bình, mới là ngày kết thúc của bạn.
- Liệt kê mọi **giao diện** (dữ liệu chia sẻ, bàn giao, điểm nối vật lý) và chỉ định người phụ trách cùng phương pháp kiểm soát, giống như công tác trắc địa kiểm soát ở đường hầm [4].
- Kiểm tra **dự trữ thời gian (float)** ở từng mũi thi công; hãy nhớ rằng dự trữ nằm ngoài đường hợp lưu không bảo vệ được ngày kết thúc.
- Tách biệt **đường cơ sở bàn giao** (phạm vi, chi phí, tiến độ) khỏi **sổ đăng ký lợi ích**, và báo cáo chúng riêng rẽ.
- Ghi nhận các rủi ro bên ngoài (thời tiết, tiếp cận, an ninh) có thể làm gián đoạn vận hành ngay cả sau khi bàn giao [1].

## Góc ôn tập
Một siêu dự án được xây từ hai đầu hướng về một mốc đột phá ở giữa. Mũi thi công phía Anh có 60 ngày dự trữ thời gian; mũi phía Pháp nằm trên đường hợp lưu. Đội phía Pháp báo cáo trễ 30 ngày. Tác động đúng đắn lên ngày kết thúc dự án là gì?
A. Không tác động, vì mũi phía Anh có dự trữ thời gian để hấp thụ.
B. Trễ 15 ngày, vì hai mũi thi công chia sẻ phần trễ.
C. Trễ 30 ngày, vì mũi phía Pháp nằm trên đường hợp lưu.
D. Không tác động cho đến khi độ trễ vượt quá dự trữ thời gian của phía Anh.

**Đáp án:** C — đường hợp lưu (đường dài nhất) chi phối thời điểm kết thúc dự án, nên một độ trễ trên đường này truyền thẳng tới ngày kết thúc; dự trữ thời gian ở mũi thi công kia không liên quan đến thời điểm kết thúc.

---
*Business Daily · 2026-12-08 · grounded & fact-checked · deepseek-chat*
