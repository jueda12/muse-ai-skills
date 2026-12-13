---
name: benchmark-checklist
description: 跑完 benchmark、量完速度或效能之後，喺報告或據以行動之前用嚟 vet 個數字。涵蓋 limiter、調參污染、錯誤、重複跑、end-to-end 相關性。當要講「快咗幾倍／慢咗幾多」或寫效能結論時使用。
---

# Benchmark checklist

跑完之後、講出口之前，逐項過。呢個係 `explain-the-number` 嘅執行版。

## 1. 先寫落 baseline
- baseline 同 candidate **同一部機、同一時間窗、同一輸入**。
- 記住具體版本（build hash / 檔案 mtime）。唔知自己量緊邊個版本，就係未開始。

## 2. 揾 limiter
- 個數字被咩限制？CPU / GPU paint / 網絡 / IO / 演算法 / 上游節奏？
- 未揾到 limiter 之前，任何「優化」都係猜。
- 例：LunchDraw 卡頓真兇係 `filter: drop-shadow` ×10（每格重跑 10 次 filter pass），唔係 mask。

## 3. 調參污染
- 有冇順手改咗第二樣嘢？（tuning、cache、warm-up、並行度）
- 一次只改一個變量，否則只得到一個「合併後」嘅數字，唔知邊樣有效。

## 4. 錯誤同例外
- 有冇靜靜失敗、靜靜 fallback、靜靜跳過？
- 例：.bat 報成功但冇改任何檔；`vite build` 綠燈但瀏覽器 `Can't find variable`。

## 5. 重複跑
- 至少 3 次，睇分佈唔係睇最好嗰次。
- 抖動大過差異 = 呢個 benchmark 分唔到嘢。

## 6. End-to-end 相關性
- 呢個微觀數字同用戶感受到嘅嘢有咩關係？
- 例：relay 出數據「一批批暴衝」（幀間隔中位 2ms，但 0ms 塞幾十幀後停 150-340ms）—— 量平均 fps 睇唔到，量**停頓分佈**才睇到「一秒一窒」。

## 7. 講出口
一句話講清：量到幾多、咩限制住、量嘅係唔係真嘢、仲有咩未量到。
