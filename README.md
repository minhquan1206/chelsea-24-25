# Chelsea FC 2024/25 Premier League Analysis

End-to-end performance analysis of Chelsea FC in the 2024/25 Premier League season using Excel, Power Query, and Power BI.

## Phát hiện chính
- Cả mùa: 20 thắng, 9 hòa, 9 thua, 69 điểm, ghi 64 bàn và thủng lưới 43.
- Sân nhà được 41 điểm, sân khách 28 điểm.
- Palmer đạt 0,65 bàn + kiến tạo mỗi 90 phút, trung bình cầu thủ trong giải (không tính thủ môn) là 0,21.

![Điểm tích lũy](images/points.png)
![Sân nhà và sân khách](images/home_away.png)
![Cầu thủ](images/players.png)

## Chạy lại
```
python -m pip install pandas matplotlib openpyxl
python chelsea_analysis.py
```

## Scope & Highlights
- Full 38-match season log (home/away splits, results, points trajectory)
- Squad attacking & defensive metrics, set-piece & goalkeeper performance
- Root-cause breakdown of form fluctuations and key bottlenecks
- Executive presentation deck and interactive report export

## Deliverables
| File | Description |
| :--- | :--- |
| `chelsea2024-2025.xlsx` | Cleaned dataset, Power Query transformations, summary tables |
| `final.pbix` | Power BI model, DAX measures, interactive dashboards |
| `final.pdf` | Static dashboard export for quick viewing |
| `final.pptx` | Final presentation deck |

## Tools
Excel · Power Query · Power BI · DAX
