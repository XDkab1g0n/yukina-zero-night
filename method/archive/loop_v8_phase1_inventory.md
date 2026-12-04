# LOOP v8｜第一階段：資產清冊與架構診斷
　
基準：`79d0256fa53937d2884df921a84e3e0a2dda5ba1`（main，2026-12-04 23:29 台灣時間）；施工分支 `method/loop-v8-clean-sheet`。本檔是研究紀錄，不是現行規範或角色輸入。第一階段僅新增本清冊，不修改既有檔案。新版設計方向由使用者指定：統一單視窗常規流程，一次 W–R–W；雙 Agent 的最佳上下文分配另研究，不為此建立平行流程。

## 1. 基準與資產邊界

固定 Git tree `5e44a3edf42e3f08370efb7f46c8928ca8ccc672`，recursive tree 未截斷，共 340 個 blob：method 20、workshop 204、world 59、stories 30、examples 17、source_guides 3、templates 1、根目錄 6（含 .gitignore）。無 .github 或 scripts 目錄。正典、正文、範文和歷史工作產物均不是本次重構的內容修改對象。

分類：
- **保留**：具有獨立創作或工程價值。
- **重建**：功能仍需要，但現行結構與角色權責過時。
- **封存**：只服務舊常規流程或歷史實驗；不再預設載入。Git 固定版本仍可讀。
- **待驗證**：存在可用價值的假說，先不立成新常規。
以下都是下一階段的處置建議，不是已執行的變更。

## 2. 入口、規範與知識資產

| 路徑 | 現行職能及依賴 | 處置與理由 |
|---|---|---|
| README.md | 唯一來源、正典權責、任務路由、公開邊界、交付入庫 | 重建路由；保留繁中台灣用語、預設時期、正典權責、使用者指定優先、篇內新創、公開邊界及定稿條件。不可將這些跨流程原則散進每個 prompt。 |
| AGENTS.md | 主控先讀 README、被指派角色跳過入口 | 重建極短路由，與 CLAUDE.md 同步；單 Agent 無須假裝是三個代理。 |
| CLAUDE.md | 與 AGENTS 內容相同 | 同上；避免多平台入口分岔。 |
| .gitignore | Python cache、環境檔、私人檔排除 | 保留。 |
| WRITING_GUIDE.md | 文學美學、人物、節奏、戰鬥與按需選讀 | 保留文學內容；檢查 LOOP、reading_protocol、write 模板引用。掃描器只是提醒。 |
| current_canon.md / world/（60 檔） | 主管原文與時期、人物、場所、組織、道具 | 保留，不能用 Atlas 或歷史正文替代；不因重構縮減正典。 |
| source_guides/periods.md | 世界、雪奈時期定位 | 保留，指向 README、reading_protocol；角色權責變化不影響索引本身。 |
| source_guides/characters.md | 配角定位 | 同上。 |
| source_guides/organizations_places.md | 組織、場所、道具定位 | 同上。 |
| templates/character_sheet.md | 新角色設定卡 | 保留；非創作流程要求。 |
| stories/（30 檔） | 正式作品 | 保留全文及元資料，不改歷史流程標記。 |
| examples/README.md | S／A 級及題材選讀 | 保留，避免變成固定必讀包。 |
| examples/classics_index.md / archive_index.md / selected_examples.md / editorial_notes.md | 歷史全文、回查、相容定位、讀者證據與可遷移的文學洞見 | 保留；固定版本回查與原稿證據有價值。 |
| examples/{character,combat,ghost,intimacy,military_dark,school_comedy}.md、classics/01–06 | 12 份選文及歷史佳作 | 保留，不作正典；不為方法變更重寫範文。 |

## 3. method 全部 20 檔清冊

| 檔案 | 大小（UTF-8 bytes） | 建議 | 實質保留的能力／理由 |
|---|---:|---|---|
| LOOP.md | 4515 | 從零重建 | 統一 P–W–R–W；常規一次審修；P 已定題可省；尊重使用者選題；原稿可直接保留、必要時退回；藝術自主、定稿責任、K 讀後指定。不要保留必經主控、兩階段 R 或模式分流。 |
| SWMT.md | 1744 | 封存 | 「開始／繼續／退回／grill-me」、固定來源、跨輪狀態與按需停點應移植；R01–R09 不再是新篇強制輪次。 |
| workspace.md | 2941 | 重建 | 最小帳本、實際產物先寫後更新進度、不可覆蓋已交付原稿、審稿版本、固定方法／正典與工作 HEAD 分開、恢復與失效、結案歸檔。刪除強制主控轉譯及 R1/R2 專用隔離規則。 |
| reading_protocol.md | 3168 | 重建 | 完整語意單位、條件例外、跨時期與主管原文裁決、按問題取用、有效來源重用；核心卡和資料包只是選項，不要求另建主控摘要。 |
| creative_atlas.md | 4555 | 原樣保留 | P 的精簡創意入口；目前無充分對照證明應再改，非正典。 |
| idea_log.md | 3825 | 保留資料，微調路由 | 現行開頭明寫主控選題、R2 按題材選摘要，保留題目〈請帶路〉亦由主控管理。新版需改為實際承擔定案／審稿者；作品表、保留題目、近作回饋不動。 |
| prompts/propose.md | 112 | 原樣保留 | 一句自由探索；不塞入正典檢查、歷史病灶或指定結尾。 |
| prompts/write.md | 1026 | 從零重寫 | W 自行深化 C、理解人物、必要回查、完整正文；保留藝術自主及依實際需要補對帳。不要求 W 先取得另一角色寫好的 brief。 |
| prompts/read.md | 618 | 封存 | 保留從實際閱讀效果出發的思想，不再獨立交冷讀軌跡。 |
| prompts/edit.md | 1065 | 封存，重建 review.md | R 一次完整閱讀與鑑賞、具體正文證據、有收益的改善、保留亮點；不要拼接成兩份報告或強制先完成 R1。 |
| prompts/revise.md | 484 | 從零重寫 | W 直接判斷 R 意見、保留作品生命力、按需回查、順讀最終全文及定稿；無收益可沿用 V1。 |
| prompts/canon_check.md | 1242 | 保留功能、調整權責 | K 仍僅由使用者讀過正文後明確要求；原文查核有獨立價值。末段主控召回原 K 的文字需改，不能維持舊職位。 |
| prompts/recheck.md | 615 | 待驗證／按需 | 受影響因果、重寫可能引入退化；不設固定追加輪。可在有實際需求時復用，不必強制額外模板。 |
| prompts/pitch.md | 389 | 待驗證／退出常規 | 同綱多走法或競稿有研究價值，非每篇必需；使用者指定時按任務選用。 |
| context_pack_tool.md | 1510 | 保留可選工具手冊 | 有來源摘錄、讀取上限、離線／跨環境需求才用；不再是主控的預設工作。 |
| build_context_pack.py | 10429 | 保留可選工具 | 以 heading 或行號提取、來源 hash/HEAD/dirty、UTF-8 bytes 分片、manifest 與 check；不保證語意涵蓋或符合指定 commit。工具本身未綁定 SWMT 輪次。 |
| verify_prose.py | 11440 | 保留可選工具 | 定位簡體字、反覆句型、比喻、重複反應等；不提供文學 PASS/FAIL，無強制清空。 |
| test_method_tools.py | 10787 | 保留 | 13 個 test_* 方法（摘錄完整性、限制、改動、CLI、重複提醒、字面掃描等）；靜態閱讀已完成，本階段不改工具，未重新執行測試。 |
| archive/iteration_log.md | 54203 | 封存既有研究 | 不改歷史；特別保留工具、用量、失敗病例和實驗條件，勿把舊判斷當新規範。 |
| archive/idea_archive_202611-20261204.md | 26989 | 封存既有研究 | 舊題材及衝突紀錄、慣性研究；按需回查，不擴大常規輸入。 |

## 4. 依賴與注意力：哪些舊機制真的應移植？

### 需要移植的工程不變量

1. 固定來源與實際稿件版本是兩個維度。新分支工作 HEAD 變動不等於新正典；指定舊案依舊案固定來源的方法及正典，若要遷移需明確決定。Git 檔案的 blob 與來源 commit 不可混淆。
2. 正典以主管原文裁決。搜尋只定位；必要時讀完整小節與交叉參照。新創自由；核心設定未獲授權不自動改。
3. V1、重要的修訂稿、原始 R 意見獨立保留；版本可比較。進度依實際存在的有效產物，不以角色宣稱為準。中斷後先查檔，不重跑已有有效成果。
4. 新篇依實際題材開發；續寫讀真正的上一段全文及必要連續性，勿以帳本或摘要代替小說。使用者指定行動優先。
5. 定稿要有完整正文、篇內新創標記及 idea_log 記錄；工作區不是正典。公開 workshop 的既有授權、私人檔／匿名對照的例外不變。
6. W 的修訂權與文學品質責任不可被工程驗收替代；R 應指出實際閱讀收益，不以改動量、句型配額或完成表格評價。

### 應退出常規的舊架構成本

- R02 主控先讀原典，再寫核心卡、摘錄、回查路線供 W 重新理解；這對沒有共享上下文的特定任務可有用，但不應預設。
- R04／R05／R06 各重述一次同一問題。今天的雪奈是壞人之 R1 11437 B、R2 8963 B、revision_brief 5055 B，共 25455 B，接近 V2 27034 B。這是工作檔體積，不是 token 測量；仍保留 R 發現的問題與正典裁決功能，而非否定所有審稿。
- 強制分檔 reader_background、reading_goal、w_v1_notes、w_v2_notes、final_review、revision_brief：不因曾有用途便要求每篇生產，按續作／跨上下文需要保存。
- SWMT／獨立多代理各自分流、固定八輪、獨立主控職位：全部退出新常規。單一視窗共享既有 context，切換名稱不清除它；實際 KV cache 重用與計費由執行環境決定。
- 對 P＋R／W 的 Agent 分配不應設成正式規範。P 知道自己的點子可能錨定 R；W 自己開發也可能累積大量正典。兩者是待測權衡，不是已知最優解。

### 權責缺口（第二階段需要決定的實質問題，不是增加角色）

- 使用者未授權自選、或要求改指定核心方向時，誰等待選題決定？保留使用者決策，不讓 W 無條件接管。
- 〈請帶路〉保留題目及近作比對由哪個職責處理？建議 W 定案時取用，避免強迫 P 讀近期題材而被錨定；若 P 提出保留題目，選擇時處理。
- R 發現設定疑義：W 回查原文並裁決，K 仍依使用者明確觸發。R 不必把審稿變成整套設定重讀。
- W 不接受 R 的重大建議時應基於作品效果選擇，不必另請第三個主控。原 W 優先是上下文重用偏好，第三方接手已有成功案例，不應硬性限定。
- 「W–R–W 一次常規」不等於強制改稿或放棄必要重寫；原稿成立可直接定稿，重大未解決問題可按需返回，而非固定 R09。

## 5. 引用關係與舊案相容

已直接核對的現行引用：
- AGENTS、CLAUDE → README；README → LOOP、SWMT、reading_protocol、workspace、8 個角色模板、Atlas、WRITING_GUIDE、examples、source_guides、角色模板／設定入口。
- LOOP ↔ SWMT（分流／輪次）；兩者 → workspace、reading_protocol、角色模板。LOOP → Atlas、idea_log、README、archive/iteration_log。
- workspace → LOOP、README；reading_protocol → README、LOOP、source_guides、context_pack_tool；context_pack_tool → reading_protocol、build_context_pack.py。
- WRITING_GUIDE → LOOP、reading_protocol、write.md、verify_prose.py、examples/README；三份 source_guides → README、reading_protocol。角色模板 canon_check/revise/recheck/pitch 等包含舊主控、原 W、分輪語意；重建時一起修。
- idea_log → archive 及 stories／workshop；表頭有舊角色引用，內容保護與路由更新應分開。
- examples 的 5 份入口／選評及 12 份正文或專項選文檢查：後者沒有掃描到 SWMT、LOOP、方法模板、R01–R09 等指定方法詞；範文歷史索引連向固定 commit 和舊工作區，保留。
- workshop/swmt-v0.1/protocol.md 明確是歷史方案，內有現行 SWMT 相對連結及更早模板路徑。後續封存 SWMT 時，歷史內容不重寫；可由固定來源 commit 解決回查，若需要相容入口應保持極薄、且不成為正式流程。

實際恢復案例：
- 目前唯一 active 檔為 `workshop/active/20261204_新篇SWMT/ledger.md`。來源 `b8efa3757406d5c0e2613f861c65d95d8386c99e`，SWMT v1.1，R01 完成，R02 未做，四個候選尚未選定。不能以 v8 階段名覆寫帳本；恢復時依固定版讀舊方法及實際舊產物。新篇流程與舊案恢復要區分，不是兩套現行寫作規範。
- `workshop/20261201_出席自己的葬禮/README.md`：七章暫停、未定稿，下一章尚未選；不在 active。按篇名恢復須保留，不能只掃 active 就判定沒有可續寫的舊連載。
- 《死刑犯的鋼琴》與《今天的雪奈是壞人》已結案、保留原來 V1/V2、審稿及固定方法來源（分別 7590db1…、8aa163d5…）。不能把歷史審稿重寫成 v8，也不應重開案件。
- 22 個 workshop 頂層案件／研究目錄（含 active 下唯一案件）均已盤點；其 204 份檔保留為歷史及舊案資產，不需要逐篇遷移。

## 6. 實證與反例

iteration_log §§16–23 記錄同視窗 SWMT 首篇、文件精簡、來源與檔案交接煙霧測試；其中 `3678a814ef399c0a529bce1e32db12bcf0d15b8c`、`e87ee1143a68b24c36537d3ef4bf7e782dbde11d` 是舊測試證據，不是本次新測試。歷史 §§2、5 顯示主控直接修改曾引入新矛盾，原寫手較熟悉時空；速查卡取代原文摘錄曾有品質退化。這支持保留原文理解、W 修訂與必要影響檢查，不支持復活所有舊規則。
　
兩篇最新結案可作新舊對照固定 V1；鋼琴篇的音樂動機回收、電影篇的實拍與首映資訊重分配皆有可查文字收益。兩篇尚無使用者定稿評價、無完整控制對照、無可靠 token 數據。現行 R1/R2 有價值，不等於分開兩輪必要。
　
雙 Agent 實驗（獨立於新方法）：
- A：P、開發、W 在一上下文；R 在另一上下文。
- B：P、開發、R 在一上下文；W 在另一上下文。
- C：P＋R 在一上下文；開發、W 在另一上下文。
- 固定同一入選 C、同模型與合理等價推理預算；避免把相同對話換角色誤作獨立 Agent。比較實際小說盲評、人物與創意、修訂收益、有效 context、重複讀取及可取得用量。C 優先測試不是 C 已勝出。另做固定 V1 的舊 R1/R2/裁決 vs 一次 R；單視窗新篇測試只證功能性。無 token 資料時不以 bytes 假裝實測。

## 7. 第一階段驗收與下一步

- 基準完整樹已核對；現行方法文件（非 archive）及 8 份模板、工具與測試原始碼完整閱讀（含本對話稍早同一固定版本的已讀資料）。README、AGENTS、CLAUDE、WRITING_GUIDE、5 份範文入口／選評亦完整閱讀。三份 source_guides、角色卡模板及 archive 取得全文供標題和引用定位，archive 深讀近期 §§16–23 及相關歷史條目，未把全史逐行閱讀作必要前提。
- 使用固定版本檔案直接檢查現行入口與依賴；12 份選文／佳作、current_canon、世界核心、兩份歷史／早期連載索引做指定方法詞掃描。GitHub code search 回傳 incomplete_results=true，批量掃描所有 world/stories 遇到單次工具呼叫上限。因此不宣稱全 340 檔的每個文字引用均掃完；全 repo 文字／相對連結掃描及舊路徑相容驗收留整體施工驗收階段，現行方法依賴已可據此重建。未逐行精讀所有歷史作品、正典或 workshop，也未重跑工具測試。
- 本階段只新增研究筆記，既有內容不修改，不做新版 prompt、不遷移舊案、不做新作試跑。
- 第二階段：先以 P–W–R–W 的職責寫一份最小 LOOP 與 W、R、Revise 草案，確定定案、作品品質及使用者決策的責任；依實際需要再引入 reading_protocol/workspace。不要把本清冊每條研究假說轉成規則。後續在同一分支完成相容與一致性後才考慮合併 main。
