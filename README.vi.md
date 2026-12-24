# Dự báo nhu cầu bằng AI trong quản lý chuỗi cung ứng

[English](README.md) · [Français](README.fr.md) · [Nederlands](README.nl.md) · **Tiếng Việt**

**Kim Phuc Tran · ENSAIT – Université de Lille**

[Tải bài thực hành](https://github.com/kimphuctran/demand-forecasting-scm-ai/archive/refs/heads/master.zip) · [Hướng dẫn tiếng Pháp](docs/guide-fr.md) · [Đề bài](docs/student-brief.md) · [Mở Colab](https://colab.research.google.com/github/kimphuctran/demand-forecasting-scm-ai/blob/master/notebooks/01_issue_time.ipynb)

[![Dự báo bốn tuần cho áo len đen tại Lille](docs/forecast-lab.jpg)](https://github.com/kimphuctran/demand-forecasting-scm-ai/archive/refs/heads/master.zip)

Nhấp vào ảnh để tải tệp ZIP, giải nén rồi mở `index.html`. Giữ nguyên thư mục `data` bên cạnh tệp này. Chọn Tiếng Việt trong trình đơn. Ứng dụng chạy ngoại tuyến.

Một chuỗi cửa hàng bán áo len tái chế màu đen và màu be tại Lille, Paris, Lyon, Nantes và Strasbourg. Tuần này bán được 50 áo. Có đúng 50 lượt hỏi mua hay có 80 lượt nhưng kho chỉ còn 50 áo? **Mô hình đã học cách dự báo đại lượng nào?**

Mười chuỗi dữ liệu mô phỏng theo tuần kéo dài từ tháng 1/2023 đến tháng 12/2025. Hãy dự báo trước từ một đến bốn tuần, ước tính nhu cầu khi hết hàng và chọn dự báo có thể chuyển cho nhóm lập kế hoạch.

## Hai buổi thực hành, mỗi buổi hai giờ

| Hoạt động | Yêu cầu | Mở |
|---|---|---|
| [01 · Thời điểm dự báo](notebooks/01_issue_time.ipynb) · 65 phút | Kiểm tra khi nào có thông tin khuyến mãi và so sánh mô hình theo từng kỳ dự báo. | [Colab 01](https://colab.research.google.com/github/kimphuctran/demand-forecasting-scm-ai/blob/master/notebooks/01_issue_time.ipynb) |
| [Nhật ký](docs/student-brief.md#forecast-journal) · 30 phút | Chốt ước lượng, ghi lý do điều chỉnh và đo giá trị tăng thêm. | [Ngoại tuyến](https://github.com/kimphuctran/demand-forecasting-scm-ai/archive/refs/heads/master.zip) |
| [02 · Nhu cầu bị kiểm duyệt](notebooks/02_censored_demand.ipynb) · 55 phút | Đối chiếu sai số của 800 dự báo có ghi ngày khi dùng lượng bán và nhu cầu làm biến đích. | [Colab 02](https://colab.research.google.com/github/kimphuctran/demand-forecasting-scm-ai/blob/master/notebooks/02_censored_demand.ipynb) |
| [03 · Bất định và phân cấp](notebooks/03_uncertainty.ipynb) · 90 phút | Hiệu chuẩn khoảng dự báo, kiểm tra tổng bốn tuần của từng cửa hàng và toàn chuỗi. | [Colab 03](https://colab.research.google.com/github/kimphuctran/demand-forecasting-scm-ai/blob/master/notebooks/03_uncertainty.ipynb) |
| [04 · Màu mới](notebooks/04_launch.ipynb) · 75 phút, tự chọn | Trước lần bán đầu tiên, so sánh cách dùng sản phẩm tương tự với cách học từ dữ liệu gộp để dự báo tổng lượng và phân bố theo tuần. | [Colab 04](https://colab.research.google.com/github/kimphuctran/demand-forecasting-scm-ai/blob/master/notebooks/04_launch.ipynb) |

Bắt đầu từ bài 01. Ghi lại các lựa chọn trên tập xác thực trước khi xem kết quả kiểm thử. Để trống ô ước lượng trong nhật ký nếu muốn giữ dự báo của mô hình. Ghi lý do và tải CSV trước khi tải lại trang. Dữ liệu nhập chỉ lưu trong thẻ trình duyệt.

## Mạch học tại ENSAIT

Bài thực hành kế thừa các môn Algorithmic Thinking và Information Systems, kết nối việc ra quyết định trong [Business Analytics Lab](https://github.com/kimphuctran/business-analytics-lab) với phương pháp của [SCM Academy](https://github.com/kimphuctran/scm-academy). Sản phẩm cuối cùng là đề xuất chuyển dự báo cho nhóm lập kế hoạch.

*Prévision des ventes avec de l’IA* (21–23, 32–39) · *Prévision des ventes textiles avec l’intelligence artificielle* (§§ 4–10) · *Supply Chain I*

Mô phỏng giữ cách đánh giá trên 20 tuần cuối như trong bài giảng và tách riêng nhu cầu ẩn để đánh giá hồi cứu. Kết quả có thể khác ví dụ trên lớp.

[Quy trình](docs/protocol.md) · [Tiêu chí đánh giá](docs/student-brief.md) · [Mẫu đề xuất](docs/release.md) · [Giao diện tiếng Pháp](docs/simulation-fr.jpg)

## Chạy trên máy cá nhân

Để chạy các notebook, dùng Python 3.10 trở lên trong môi trường mới. Chạy các lệnh sau từ thư mục đã giải nén.

```bash
python -m pip install -r requirements.txt jupyterlab
python -m jupyterlab
```

Trong Colab, các bài 01–03 kiểm tra dữ liệu và mã nguồn của một phiên bản công khai cố định. Bài 04 tự sinh dữ liệu trong bộ nhớ. Dùng các lệnh sau để kiểm thử và tạo lại dữ liệu.

```bash
python -m unittest discover -s tests -v
python forecast.py
```

Giá trị khởi tạo 2026 dùng để tạo lại `data/weekly.csv` và `data/replay.js`. Trình duyệt dùng gradient boosting cho mọi kỳ dự báo. Các notebook dùng tập xác thực để chọn mô hình riêng cho từng kỳ. Phiên bản thư viện có thể làm kết quả chênh lệch nhẹ. Xem [môi trường tham chiếu](requirements-reference.txt).
