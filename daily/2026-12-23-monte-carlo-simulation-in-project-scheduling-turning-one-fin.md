## 📰 Business headlines

- **[Inside Amazon's Great Coding Reset](https://www.businessinsider.com/amazon-ai-reset-career-ladder-software-engineers-2026-12)** — _Business Insider_
  Amazon's push for a leaner company is turning software engineers into managers of AI agents, reshaping career prospects.
- **[China and EU criticise US move to restrict AI chip exports](https://www.bbc.co.uk/news/articles/ckq66r34m9z0o?at_medium=RSS&at_campaign=rss)** — _BBC Business_
  China and the EU criticised US restrictions on AI chip exports, with Beijing warning of countermeasures if the US presses ahead.
- **[Nearly 1 in 5 AI-adopting firms in Singapore cut hiring in Q3](https://e.vnexpress.net/news/business/economy/nearly-1-in-5-ai-adopting-firms-in-singapore-cut-hiring-in-q3-5158972.html)** — _VnExpress International_
  Almost a fifth of AI-adopting firms in Singapore scaled back hiring in Q3, a survey found.
- **[Chinese brands target urban consumers as they expand in Vietnam](https://e.vnexpress.net/news/business/chinese-brands-target-urban-consumers-as-they-expand-in-vietnam-5158984.html)** — _VnExpress International_
  Chinese consumer brands are targeting Vietnam's cities, where urban workers earn 1.4 times as much as rural counterparts.
- **[Malaysian casino billionaire Lim Kok Thay’s Genting prices rights issue at 25% discount](https://e.vnexpress.net/news/business/companies/malaysian-casino-billionaire-lim-kok-thay-s-genting-prices-rights-issue-at-25-discount-5159189.html)** — _VnExpress International_
  Genting priced its rights issue at a 25% discount to raise RM1.30 billion, a major Malaysian corporate fundraising.
- **[40 years of reforms: Vietnam’s rise from a food-deficit nation to the world’s 33rd-largest economy](https://e.vnexpress.net/news/business/economy/40-years-of-reforms-vietnam-s-rise-from-a-food-deficit-nation-to-the-world-s-33rd-largest-economy-5158844.html)** — _VnExpress International_
  Vietnam's four decades of reforms took it from food-deficit nation to the world's 33rd-largest economy.

---

> Your schedule says 14 March. Your schedule does not say how likely 14 March is — and that is the number your sponsor actually needs.

## The idea in one minute

A deterministic schedule gives you one finish date built from one estimate per activity. Monte Carlo simulation replaces that single answer with a distribution: you assign a range of possible durations to each activity, run the whole network many times with random draws, and count how often the project finishes by any given date. The method is a class of computational algorithms based on repeated random sampling, used for problems with significant input uncertainty that are too complex for clean mathematical analysis [1]. In scheduling terms, it converts a stochastic network programme into usable information: the same network, but with a probability attached to each outcome rather than a single point [4].

## How it works

1. **Build the network.** Activities, dependencies, and the critical path — the ordinary schedule model.
2. **Replace point estimates with distributions.** For each activity, define a range of possible durations rather than a single figure.
3. **Sample and calculate.** The software draws a random duration for every activity, computes the network, records the finish date and the critical path. Repeat many times.
4. **Read the output as a distribution.** You get a histogram of finish dates, a mean and standard deviation, and a probability of meeting any target date.
5. **Set the commitment date from the curve, not from the mean.** Choose the date whose cumulative probability matches your risk appetite.

Event chain methodology extends this: it models risk events and the chains between them that affect the schedule, and is explicitly framed as an extension of quantitative risk analysis with Monte Carlo simulation, going beyond critical path method and critical chain project management [2]. It also aims to reduce motivational and cognitive bias in estimating, producing more realistic risk-adjusted schedules [2]. Note the contrast with critical chain project management, which emphasises levelled resources and flexible start times rather than task order and rigid dates [3] — Monte Carlo works on the network logic; CCPM works on the resources.

**Illustrative:** A four-activity chain. A = 5 days (range 4–9), B = 8 (6–14), C = 3 (2–5), D = 6 (5–11). Deterministic total = 22 days. Run 1,000 samples: the mean comes out near 26 days, the P50 near 25, the P80 near 30, and the P95 near 34. You now have a sentence you can say out loud: "22 days is our optimistic case; 30 days gives us an 80% chance." Also note that D, not A, may carry the highest criticality index — the deterministic path told you nothing about that.

## In a real project

The source material documents Monte Carlo simulation applied to the schedule of a **pipe horizontal direction drill project**: the author took the project's ordinary network programme, introduced the Monte Carlo technique into it to form a stochastic network programme, and analysed it [4]. The reported conclusion is the practical one — the stochastic network programme gives the project manager more substantial schedule information than the ordinary network programme [4]. The same logic is argued for IT programmes, where schedule management quality is described as critical and schedule risk as an important, even determinative, component of overall programme risk, given high human-resource cost [5]. The sources do not publish the drill project's dates, budget, or outcome, so treat the lesson as methodological: the value demonstrated was in the *quality of information*, not in a headline number.

## Common mistakes

- **Running the simulation on optimistic point estimates.** If every input is already a best case, 10,000 iterations just produce 10,000 copies of a fantasy. The distribution must include the bad tail.
- **Ignoring correlation.** If two activities share a crew, a supplier, or a permit, they fail together. Sampling them independently understates the tail and makes your P80 date look safer than it is.
- **Quoting the mean as the commitment.** The mean is not a promise; a 50% date means you are late half the time. Commit at the percentile your governance and contract can live with — and say which percentile it is.

## Use it on Monday

- List your five highest-uncertainty activities and give each a low / most likely / high duration — no software needed to start.
- Run the simulation and record three numbers: P50, P80, P95 finish dates.
- Identify the two activities with the highest criticality index; those are your monitoring and response priorities, not the ones with the longest bars.
- Flag correlated pairs (same resource, same vendor, same approval) and model them together.
- Write the commitment sentence explicitly: "Target date X carries a Y% probability of on-time completion."

## Exam corner

A project manager presents a deterministic schedule showing a 30 June completion. The sponsor asks how confident the team is. The PM runs a Monte Carlo simulation on the network and finds the 30 June date sits at the 45th percentile. What is the most appropriate action?

A. Accept 30 June, because the deterministic critical path is the baseline.
B. Report that 30 June has roughly a 45% chance of being met, and propose a target date at the percentile matching the sponsor's risk tolerance.
C. Add a 55% buffer to every activity duration and re-baseline.
D. Discard the simulation because the critical path is unchanged.

**Answer:** B — Monte Carlo output is read as a cumulative probability against a date, so the PM should state the confidence level and negotiate a date at an agreed percentile rather than defend a single point estimate.

## Sources

[1] [Monte Carlo method](https://en.wikipedia.org/wiki/Monte_Carlo_method) — Wikipedia
[2] [Event chain methodology](https://en.wikipedia.org/wiki/Event_chain_methodology) — Wikipedia
[3] [Critical chain project management](https://en.wikipedia.org/wiki/Critical_chain_project_management) — Wikipedia
[4] [Application of Monte Carlo Simulation in Project Schedule (2007)](https://oversea.cnki.net/kcms/detail/detail.aspx?dbcode=CJFD&filename=CJDL200702022) — academic paper
[5] [Analysis Monte Carlo Simulation's IT Project Schedule Risk Management Model (2009)](https://oversea.cnki.net/kcms/detail/detail.aspx?dbcode=CJFD&filename=JNSZ200905022) — academic paper

## Vocabulary Builder

1. **Monte Carlo simulation** — (noun, /ˌmɒnteɪ ˈkɑːrloʊ ˌsɪmjʊˈleɪʃən/) — a technique that solves a problem by repeated random sampling and aggregating the results. _Example: We ran a Monte Carlo simulation to see how often the launch date would slip._
2. **stochastic** — (adjective, /stəˈkæstɪk/) — involving random variation; not fixed or deterministic. _Example: The stochastic network programme gave the manager a range of finish dates instead of one._
3. **deterministic** — (adjective, /dɪˌtɜːrmɪˈnɪstɪk/) — producing a single, predictable result from fixed inputs. _Example: The deterministic schedule showed 22 days, which turned out to be our optimistic case._
4. **criticality index** — (noun, /krɪtɪˈkæləti ˈɪndeks/) — the percentage of simulation runs in which an activity falls on the critical path. _Example: Activity D had the highest criticality index, so we watched it daily._
5. **baseline** — (noun, /ˈbeɪslaɪn/) — the approved version of schedule, scope, or cost against which performance is measured. _Example: We re-baselined after the sponsor accepted the P80 date._
6. **float** — (noun, /floʊt/) — the amount of time an activity can slip without delaying the project or a successor. _Example: The simulation showed that the float we had counted on disappeared in the worst-case runs._
7. **risk-adjusted schedule** — (noun, /rɪsk əˈdʒʌstɪd ˈskedʒuːl/) — a schedule that reflects quantified uncertainty rather than best-guess durations. _Example: Event chain methodology aims to produce a more realistic risk-adjusted schedule._
8. **quantitative risk analysis** — (noun, /ˈkwɑːntɪteɪtɪv rɪsk əˈnæləsɪs/) — numerically evaluating the probability and impact of identified risks on objectives. _Example: Monte Carlo simulation is the workhorse of quantitative risk analysis in scheduling._
9. **percentile** — (noun, /pərˈsentaɪl/) — the value below which a given percentage of outcomes fall. _Example: The 80th percentile date was 30 days, so we committed to that._
10. **network analysis** — (noun, /ˈnetwɜːrk əˈnæləsɪs/) — examining activity sequences and dependencies to determine schedule behaviour. _Example: Network analysis identified the chains through which a single delay could propagate._

---

# 🇻🇳 Bản tiếng Việt

## 📰 Tiêu đề kinh doanh

- **[Bên trong cuộc đại cải tổ lập trình của Amazon](https://www.businessinsider.com/amazon-ai-reset-career-ladder-software-engineers-2026-12)** — _Business Insider_
  Nỗ lực tinh gọn bộ máy của Amazon đang biến các kỹ sư phần mềm thành những người quản lý tác nhân AI (AI agent), định hình lại triển vọng nghề nghiệp.
- **[Trung Quốc và EU chỉ trích động thái của Mỹ nhằm hạn chế xuất khẩu chip AI](https://www.bbc.co.uk/news/articles/ckq66r34m9z0o?at_medium=RSS&at_campaign=rss)** — _BBC Business_
  Trung Quốc và EU chỉ trích các hạn chế của Mỹ đối với xuất khẩu chip AI, trong đó Bắc Kinh cảnh báo sẽ có biện pháp đáp trả nếu Mỹ tiếp tục triển khai.
- **[Gần 1/5 doanh nghiệp Singapore ứng dụng AI cắt giảm tuyển dụng trong quý III](https://e.vnexpress.net/news/business/economy/nearly-1-in-5-ai-adopting-firms-in-singapore-cut-hiring-in-q3-5158972.html)** — _VnExpress International_
  Một khảo sát cho thấy gần một phần năm doanh nghiệp ứng dụng AI tại Singapore đã thu hẹp tuyển dụng trong quý III.
- **[Các thương hiệu Trung Quốc nhắm tới người tiêu dùng thành thị khi mở rộng tại Việt Nam](https://e.vnexpress.net/news/business/chinese-brands-target-urban-consumers-as-they-expand-in-vietnam-5158984.html)** — _VnExpress International_
  Các thương hiệu tiêu dùng Trung Quốc đang nhắm tới các thành phố của Việt Nam, nơi lao động thành thị kiếm được gấp 1,4 lần so với lao động nông thôn.
- **[Genting của tỷ phú sòng bạc Malaysia Lim Kok Thay chào bán quyền mua với mức chiết khấu 25%](https://e.vnexpress.net/news/business/companies/malaysian-casino-billionaire-lim-kok-thay-s-genting-prices-rights-issue-at-25-discount-5159189.html)** — _VnExpress International_
  Genting chào bán quyền mua (rights issue) với mức chiết khấu 25% để huy động 1,30 tỷ RM, một thương vụ huy động vốn lớn của doanh nghiệp Malaysia.
- **[40 năm đổi mới: Việt Nam vươn lên từ quốc gia thiếu lương thực thành nền kinh tế lớn thứ 33 thế giới](https://e.vnexpress.net/news/business/economy/40-years-of-reforms-vietnam-s-rise-from-a-food-deficit-nation-to-the-world-s-33rd-largest-economy-5158844.html)** — _VnExpress International_
  Bốn thập kỷ đổi mới đã đưa Việt Nam từ một quốc gia thiếu lương thực trở thành nền kinh tế lớn thứ 33 thế giới.

---

> Lịch trình của bạn ghi ngày 14 tháng 3. Lịch trình của bạn không nói ngày 14 tháng 3 có khả năng xảy ra cao đến mức nào — và đó chính là con số mà nhà tài trợ (sponsor) của bạn thực sự cần.

## Ý tưởng trong một phút

Một lịch trình tất định (deterministic schedule) cho bạn một ngày hoàn thành duy nhất được dựng từ một ước lượng cho mỗi công việc. Mô phỏng Monte Carlo thay thế câu trả lời đơn lẻ đó bằng một phân phối: bạn gán cho mỗi công việc một khoảng thời lượng khả dĩ, chạy toàn bộ mạng lưới nhiều lần với các lần rút ngẫu nhiên, rồi đếm xem dự án hoàn thành trước một ngày bất kỳ với tần suất bao nhiêu. Phương pháp này là một lớp thuật toán tính toán dựa trên lấy mẫu ngẫu nhiên lặp lại, được dùng cho những bài toán có độ bất định đầu vào đáng kể và quá phức tạp để phân tích toán học gọn gàng [1]. Xét về mặt lập tiến độ, nó chuyển một chương trình mạng lưới ngẫu nhiên (stochastic network programme) thành thông tin hữu dụng: vẫn mạng lưới đó, nhưng mỗi kết quả đi kèm một xác suất thay vì một điểm đơn lẻ [4].

## Cách thức hoạt động

1. **Xây dựng mạng lưới.** Các công việc, quan hệ phụ thuộc và đường găng (critical path) — mô hình lịch trình thông thường.
2. **Thay ước lượng điểm bằng phân phối.** Với mỗi công việc, xác định một khoảng thời lượng khả dĩ thay vì một con số duy nhất.
3. **Lấy mẫu và tính toán.** Phần mềm rút ngẫu nhiên một thời lượng cho mỗi công việc, tính toán mạng lưới, ghi lại ngày hoàn thành và đường găng. Lặp lại nhiều lần.
4. **Đọc kết quả đầu ra như một phân phối.** Bạn nhận được biểu đồ tần suất (histogram) của các ngày hoàn thành, giá trị trung bình và độ lệch chuẩn, cùng xác suất đạt được bất kỳ ngày mục tiêu nào.
5. **Đặt ngày cam kết dựa trên đường cong, không dựa trên giá trị trung bình.** Chọn ngày có xác suất tích lũy (cumulative probability) phù hợp với khẩu vị rủi ro của bạn.

Phương pháp chuỗi sự kiện (event chain methodology) mở rộng thêm điều này: nó mô hình hóa các sự kiện rủi ro và những chuỗi liên kết giữa chúng ảnh hưởng đến tiến độ, và được xác định rõ ràng là một phần mở rộng của phân tích rủi ro định lượng (quantitative risk analysis) bằng mô phỏng Monte Carlo, vượt ra ngoài phương pháp đường găng (critical path method) và quản lý dự án theo chuỗi găng (critical chain project management) [2]. Nó cũng nhằm giảm thiên lệch về động lực và nhận thức trong khâu ước lượng, tạo ra những lịch trình đã điều chỉnh theo rủi ro thực tế hơn [2]. Hãy lưu ý sự tương phản với quản lý dự án theo chuỗi găng, vốn nhấn mạnh vào việc san bằng nguồn lực và thời điểm khởi đầu linh hoạt thay vì thứ tự công việc và ngày tháng cứng nhắc [3] — Monte Carlo tác động lên logic mạng lưới; CCPM tác động lên nguồn lực.

**Minh họa:** Một chuỗi bốn công việc. A = 5 ngày (khoảng 4–9), B = 8 (6–14), C = 3 (2–5), D = 6 (5–11). Tổng tất định = 22 ngày. Chạy 1.000 mẫu: giá trị trung bình ra khoảng 26 ngày, P50 khoảng 25, P80 khoảng 30, và P95 khoảng 34. Giờ bạn đã có một câu có thể nói thành lời: "22 ngày là kịch bản lạc quan của chúng ta; 30 ngày cho chúng ta 80% khả năng hoàn thành." Cũng lưu ý rằng D, chứ không phải A, có thể mang chỉ số trọng yếu (criticality index) cao nhất — đường đi tất định không cho bạn biết gì về điều đó.

## Trong một dự án thực tế

Tài liệu nguồn ghi lại việc áp dụng mô phỏng Monte Carlo cho lịch trình của một **dự án khoan ngang ống dẫn**: tác giả lấy chương trình mạng lưới thông thường của dự án, đưa kỹ thuật Monte Carlo vào để tạo thành một chương trình mạng lưới ngẫu nhiên, rồi phân tích nó [4]. Kết luận được báo cáo mang tính thực tiễn — chương trình mạng lưới ngẫu nhiên cung cấp cho người quản lý dự án thông tin tiến độ đầy đặn hơn so với chương trình mạng lưới thông thường [4]. Logic tương tự cũng được lập luận cho các chương trình IT, nơi chất lượng quản lý tiến độ được mô tả là then chốt và rủi ro tiến độ là một cấu phần quan trọng, thậm chí mang tính quyết định, của rủi ro tổng thể của chương trình, do chi phí nhân lực cao [5]. Các nguồn không công bố ngày tháng, ngân sách hay kết quả của dự án khoan, nên hãy xem bài học này mang tính phương pháp luận: giá trị được chứng minh nằm ở *chất lượng thông tin*, chứ không phải ở một con số nổi bật.

## Những sai lầm thường gặp

- **Chạy mô phỏng trên các ước lượng điểm lạc quan.** Nếu mọi đầu vào đều đã là kịch bản tốt nhất, thì 10.000 lần lặp chỉ tạo ra 10.000 bản sao của một ảo tưởng. Phân phối phải bao gồm cả phần đuôi xấu.
- **Bỏ qua tương quan.** Nếu hai công việc dùng chung một tổ đội, một nhà cung cấp hoặc một giấy phép, chúng sẽ thất bại cùng nhau. Lấy mẫu chúng một cách độc lập sẽ đánh giá thấp phần đuôi và khiến ngày P80 của bạn trông an toàn hơn thực tế.
- **Nêu giá trị trung bình như ngày cam kết.** Giá trị trung bình không phải là một lời hứa; một ngày ở mức 50% nghĩa là bạn trễ hạn một nửa thời gian. Hãy cam kết ở phân vị (percentile) mà cơ chế quản trị và hợp đồng của bạn có thể chấp nhận — và nói rõ đó là phân vị nào.

## Áp dụng ngay thứ Hai

- Liệt kê năm công việc có độ bất định cao nhất và gán cho mỗi công việc thời lượng thấp / khả năng cao nhất / cao — không cần phần mềm để bắt đầu.
- Chạy mô phỏng và ghi lại ba con số: ngày hoàn thành P50, P80, P95.
- Xác định hai công việc có chỉ số trọng yếu cao nhất; đó là ưu tiên theo dõi và ứng phó của bạn, chứ không phải những công việc có thanh dài nhất.
- Đánh dấu các cặp tương quan (cùng nguồn lực, cùng nhà cung cấp, cùng phê duyệt) và mô hình hóa chúng cùng nhau.
- Viết rõ câu cam kết: "Ngày mục tiêu X mang xác suất Y% hoàn thành đúng hạn."

## Góc ôn tập

Một người quản lý dự án trình bày lịch trình tất định cho thấy hoàn thành vào ngày 30 tháng 6. Nhà tài trợ hỏi nhóm tự tin đến mức nào. Người quản lý dự án chạy mô phỏng Monte Carlo trên mạng lưới và thấy ngày 30 tháng 6 nằm ở phân vị thứ 45. Hành động phù hợp nhất là gì?

A. Chấp nhận ngày 30 tháng 6, vì đường găng tất định là đường cơ sở (baseline).
B. Báo cáo rằng ngày 30 tháng 6 có khoảng 45% khả năng đạt được, và đề xuất một ngày mục tiêu ở phân vị phù hợp với khẩu vị rủi ro của nhà tài trợ.
C. Cộng thêm 55% đệm vào thời lượng của mọi công việc và đặt lại đường cơ sở.
D. Loại bỏ kết quả mô phỏng vì đường găng không thay đổi.

**Đáp án:** B — Kết quả Monte Carlo được đọc như một xác suất tích lũy gắn với một ngày, nên người quản lý dự án cần nêu rõ mức độ tin cậy và thương lượng một ngày ở phân vị đã thống nhất thay vì bảo vệ một ước lượng điểm đơn lẻ.

---
*Business Daily · 2026-12-23 · grounded & fact-checked · deepseek-chat*
