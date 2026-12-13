---
name: explain-the-number
description: 報告、相信或據以行動任何「量度出嚟嘅數字」之前必過（speedup、regression、fps、耗時、記憶體、百分比、成本、測試通過率、eval 分數、勝率、命中率）。強制指出咩限制住個數字，同排除「量錯對象」。當 owner 問「呢個數字點嚟」、或要報任何實測數字時使用。
---

# Explain the number

任何數字講出口之前，先答完下面五條。答唔到就唔好當事實講 —— 要標「估」。

## 五條閘

1. **我量嘅係唔係我真係想量嘅嘢？** proxy ≠ 真嘢。
2. **咩限制住佢？** 講唔出瓶頸 = 未量完。
3. **有冇可能量錯對象？** 至少舉一個「同結果一致但成因唔同」嘅解釋，然後排除佢。
4. **重複跑會唔會一樣？** 單次讀數唔算。
5. **end-to-end 相關性？** 呢個數字同用戶真正感受到嘅嘢有咩關係？

## 每個數字都要帶標籤

同一句講埋係 **量到 / 推斷 / 估**。預測同未見過嘅成因 = 估。唔好將一個我隨手跑得到嘅檢查推俾 owner。

## 已知會呃你嘅量度方式（我哋踩過）

- **跨時間 A/B 唔算 A/B。** TP-LINK relay 波動 7.6-23 fps，跨時間量兩端得出假「5 倍偏差」結論。要**同一時間窗**量兩端。
- **headless Chromium 嘅 rAF 量唔到 paint** —— 11 個變體（連「全部拆走」）全部 8.3ms/格。要量機制：CDP `Tracing` 統計 `Paint` ms。
- **headless WebKit 唔可以做 A/B** —— 每格 320-420ms，連靜止都一樣，飽和喺頁面基線。
- **Linux fixture 喺 Windows 會假陽性** —— `/proc/forbidden/x` 變 `C:\proc\x`，而 `C:\proc` 係可以建立嘅。
- **`elementFromPoint` 證唔到「被遮」** —— `pointer-events:none` 會令 hit-test 跳過佢。
- **`getComputedStyle(transform).split(",")[3]`** —— 一旦有 `translate3d`，transform 變 `matrix3d`，第 4 個逗號值唔再係 `scaleY`。用 `new DOMMatrixReadOnly(cs.transform).d`。
- **「報成功」≠「真做咗」** —— .bat 靜靜失敗（UTF-8 無 BOM、cp950 全部唔動，零 error）。要讀結果（逐個 `os.listdir` 核對），唔係讀訊息。
- **讀嘅係唔係新版本？** 試過兩次睇舊 deploy 嘅圖／舊 build，然後以為修復無效。驗證前先確認讀嘅係新產物。

## 硬規則

- 唔可以用**單一證據**落**全稱結論**（呢族錯我犯過 4 次以上）。
- 「跑得通」唔等於「有用」。
- 數量大動嘅嘢，要數**絕對值**，唔係睇百分比（`write_row` 由 append 改 upsert 會令行數疊一倍，但 summary 每個百分比一樣靚）。
