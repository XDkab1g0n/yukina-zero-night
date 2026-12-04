# 摘錄工具操作手冊（按需）

僅供需要執行 `method/build_context_pack.py` 的資料整理者；資料選擇與回查依 `method/reading_protocol.md`。

`build_context_pack.py` 協助帶來源摘錄，不判斷涵蓋是否足夠。預設產生單一摘錄檔，不限制大小；若執行環境確有單次讀取限制，才用 `--max-bytes N` 指定每檔 UTF-8 bytes 上限。這是相容性選項，不是寫手必讀量或文學規範。

## 摘錄工具用法（給資料整理者）

範圍檔每行四欄：`來源路徑|heading|完整標題文字（不含 #）|用途`；標題須唯一，包含其子節直到下一個同級或更高標題。也相容舊的 `來源路徑|起行|迄行|用途`，但行號易隨修訂移動，重建時要人工核對選取內容。

```text
python method/build_context_pack.py workshop/active/<工作夾>/pack_spec.txt workshop/active/<工作夾>
python method/build_context_pack.py workshop/active/<工作夾>/pack_spec.txt workshop/active/<工作夾> --max-bytes 40000
python method/build_context_pack.py --check workshop/active/<工作夾>
```

工具會記錄來源雜湊、原文行號、標題與 HEAD；若工作區檔案有未提交變更，摘錄與 manifest 會自動標記 `dirty`。既有輸出不直接覆蓋，確認重建加 `--overwrite`；沿用前跑 `--check` 驗證來源與摘錄未變（不驗證語意完整）。標題改名或重複會報錯；指定 `--max-bytes` 時超長小節按行分檔，單行超出上限則報錯。
