# 摘錄工具操作手冊（按需）

僅供需要執行 `method/build_context_pack.py` 的資料整理者；資料選擇與回查依 `method/reading_protocol.md`。

`build_context_pack.py` 協助帶來源摘錄，不判斷涵蓋是否足夠。預設產生單一摘錄檔，不限制大小；若執行環境確有單次讀取限制，才用 `--max-bytes N` 指定每檔 UTF-8 bytes 上限。這是相容性選項，不是寫手必讀量或文學規範。

## 摘錄工具用法（給資料整理者）

範圍檔每行四欄：`來源路徑|heading|完整標題文字（不含 #）|用途`；標題須唯一，包含其子節直到下一個同級或更高標題。也相容舊的 `來源路徑|起行|迄行|用途`，但行號易隨修訂移動，重建時要人工核對選取內容。

```text
python method/build_context_pack.py workshop/<工作夾>/pack_spec.txt workshop/<工作夾>
python method/build_context_pack.py workshop/<工作夾>/pack_spec.txt workshop/<工作夾> --max-bytes 40000
python method/build_context_pack.py --check workshop/<工作夾>
```

第一次產生會記錄實際來源雜湊、原文行號、標題與 HEAD，未提交變更以雜湊辨識；既有輸出不直接覆蓋，確認要重建才加 `--overwrite`。沿用前跑 `--check` 驗證來源與摘錄未變；這不驗證語意完整，也不替已修改的規格檔重新選材。指定固定 GitHub commit 的工作，使用該 commit 的原始檔案或獨立 checkout；本地產包時核對 HEAD 與指定版本，並確認每個被選取的來源檔都與該 commit 中的原始內容一致。HEAD 欄位及實際檔案雜湊本身只記錄來源狀態；若工作區檔案不同，不能將其標成指定 commit 的原文。標題改名或重複會報錯。指定 `--max-bytes` 時，超長小節按行分檔，單行超出指定上限則報錯；可提高上限或改用按需分段閱讀。未指定時不分檔。
