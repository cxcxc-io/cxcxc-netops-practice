# 網工班技術測試｜考前練習

這是網工班技術測試的**考前練習**，不是正式考卷。練習不計分、不用交，也沒有期限。

## 情境

同事離職了，公司的課程網站由你接手。程式已經寫好，你**不用寫網站程式**，要負責把它交付、上線、監控，出事時修好。

## 你會練到什麼

| 階段 | 要解決的問題 | 會用到 |
| :-- | :-- | :-- |
| 一、交付 | 每次改版都能自動打包，有嚴重漏洞就擋下來 | Git、GitHub Actions、Docker、Docker Hub、Trivy |
| 二、上雲 | 客戶打得開網站，照片和主機不會隨便被存取 | VPC、EC2、S3、IAM |
| 三、監控 | 流量變多、有人一直打錯網址時會收到告警 | CloudWatch |
| 四、應變 | 網站壞了能修好，並查出是誰動的 | CloudTrail |

共 14 題，滿分 100 分。題目、給分條件和提示都在老師發的《考前作業版》文件裡。

## 開始之前

1. 按右上角的 **Use this template → Create a new repository**，建立自己的一份。名稱不要改，並選 **Public**，檢查程式才讀得到。
2. 準備 Docker Hub 帳號，以及練習專用的 AWS 專案。
3. 下載 [`inspector/cxcxc-exam-inspector.yaml`](inspector/cxcxc-exam-inspector.yaml)（打開後按右上角的下載圖示），照作業文件安裝檢查員，在狀態頁按「開始練習」。
4. 用 Codespaces 打開自己的 repo，執行 `./start.sh`，從 1-1 開始。

## 這裡有什麼

| 檔案 | 用途 | 要不要改 |
| :-- | :-- | :-- |
| `app/` | 網站程式和套件清單 | 不用 |
| `data/course.json` | 網站上顯示的課程資訊 | 1-1 和 4-4 會改 |
| `photo/course.jpg` | 要上傳到 S3 的課程照片 | 不用 |
| `start.sh` | 產生 1-1 要用的兩個分支 | 不用 |
| `inspector/cxcxc-exam-inspector.yaml` | 檢查員的安裝範本，在 AWS CloudFormation 上傳 | 不用 |
| `tools/install-trivy.sh` | 1-4 用來安裝指定版本的 Trivy | 不用 |
| `.github/workflows/exam-check.yml` | 1-2 的固定測試 | **不可以改** |

`Dockerfile` 和自動打包的設定檔要由你自己寫，所以這裡沒有。

## 請注意

- **不要把密碼、Token 或金鑰寫進檔案。** 這個 repo 是公開的，請放在 Settings → Secrets。
- AWS 資源會計費，練完請照作業文件的清理步驟刪除。
- 練習可以用 AI。正式考試不能用 AI，也不能打開這份練習，請確認每一步你自己說得出原因。
- 正式考試當天會使用另一個全新的 repo，部分題目內容也會更換。
