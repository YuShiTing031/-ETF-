# 統一投信 ETF 持股抓取工具 (PCF Data Scraper)

## 💡 專案簡介 (About)
本專案提供一套自動化工具，用於抓取統一投信 (President Securities Investment Trust) 旗下 ETF 的「投資組合申購贖回清單 (PCF)」。透過此工具，使用者可快速獲取並匯出成分股明細，適合用於投資分析與資產配置追蹤。

## 📊 支援標的 (Supported ETFs)
本工具目前對應以下統一投信 ETF 代號：

| 代號 | ETF 名稱 (代碼) | 代號 | ETF 名稱 (代碼) |
| :--- | :--- | :--- | :--- |
| **36YTW** | 00757 | **47YTW** | 00966B |
| **37YTW** | 00853B | **49YTW** | 00981A |
| **44YTW** | 00931B | **50YTW** | 009811 |
| **46YTW** | 00939 | **61YTW** | 00988A |
| **63YTW** | 00403A | - | - |

## 🚀 快速開始 (Quick Start)

### 1. 環境需求
請確保系統已安裝 Python 3.8+，並安裝必要的依賴套件：
```bash
pip install requests pandas
