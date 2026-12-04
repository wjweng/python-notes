# Python 學習筆記

從零開始的 Python 學習筆記。每一章都有可直接執行的程式碼，並提供三種讀法：在 GitHub 讀、在 Colab 互動、在網頁上直接改程式碼看結果。

## 章節

<!-- chapters:start -->

**單元一・入門**　環境、變數與型態、運算、if

| # | 章節 | GitHub | Colab | 網頁 |
| :- | :--- | :-: | :-: | :-: |
| 01 | 把開發環境準備好 | [📖](./chapters/01-environment-setup/) | [▶](https://colab.research.google.com/github/wjweng/python-notes/blob/main/notebooks/01-environment-setup.ipynb) | [⚡](https://wjweng.github.io/python-notes/web/01-environment-setup.html) |
| 02 | 註解、變數與資料型態 | [📖](./chapters/02-variables-and-types/) | [▶](https://colab.research.google.com/github/wjweng/python-notes/blob/main/notebooks/02-variables-and-types.ipynb) | [⚡](https://wjweng.github.io/python-notes/web/02-variables-and-types.html) |
| 03 | 基本數學運算 | [📖](./chapters/03-arithmetic/) | [▶](https://colab.research.google.com/github/wjweng/python-notes/blob/main/notebooks/03-arithmetic.ipynb) | [⚡](https://wjweng.github.io/python-notes/web/03-arithmetic.html) |
| 04 | if 流程控制 | [📖](./chapters/04-conditionals/) | [▶](https://colab.research.google.com/github/wjweng/python-notes/blob/main/notebooks/04-conditionals.ipynb) | [⚡](https://wjweng.github.io/python-notes/web/04-conditionals.html) |

**單元二・串列與迴圈**　list、for、while、random 模組

| # | 章節 | GitHub | Colab | 網頁 |
| :- | :--- | :-: | :-: | :-: |
| 05 | 串列（list） | [📖](./chapters/05-lists/) | [▶](https://colab.research.google.com/github/wjweng/python-notes/blob/main/notebooks/05-lists.ipynb) | [⚡](https://wjweng.github.io/python-notes/web/05-lists.html) |
| 06 | 基本 for 迴圈 | [📖](./chapters/06-for-loop/) | [▶](https://colab.research.google.com/github/wjweng/python-notes/blob/main/notebooks/06-for-loop.ipynb) | [⚡](https://wjweng.github.io/python-notes/web/06-for-loop.html) |
| 07 | random 模組 | [📖](./chapters/07-random/) | [▶](https://colab.research.google.com/github/wjweng/python-notes/blob/main/notebooks/07-random.ipynb) | [⚡](https://wjweng.github.io/python-notes/web/07-random.html) |
| 08 | random 模組：種子與狀態 | [📖](./chapters/08-random-seed/) | [▶](https://colab.research.google.com/github/wjweng/python-notes/blob/main/notebooks/08-random-seed.ipynb) | [⚡](https://wjweng.github.io/python-notes/web/08-random-seed.html) |
| 09 | 專題：密碼產生器 | [📖](./chapters/09-password-generator/) | [▶](https://colab.research.google.com/github/wjweng/python-notes/blob/main/notebooks/09-password-generator.ipynb) | [⚡](https://wjweng.github.io/python-notes/web/09-password-generator.html) |
| 10 | 進階 for 迴圈 | [📖](./chapters/10-advanced-for-loop/) | [▶](https://colab.research.google.com/github/wjweng/python-notes/blob/main/notebooks/10-advanced-for-loop.ipynb) | [⚡](https://wjweng.github.io/python-notes/web/10-advanced-for-loop.html) |
| 11 | while 迴圈 | [📖](./chapters/11-while-loop/) | [▶](https://colab.research.google.com/github/wjweng/python-notes/blob/main/notebooks/11-while-loop.ipynb) | [⚡](https://wjweng.github.io/python-notes/web/11-while-loop.html) |

**單元三・函數與資料結構**　函數、字典、元組、集合、變數範圍

| # | 章節 | GitHub | Colab | 網頁 |
| :- | :--- | :-: | :-: | :-: |
| 12 | 函數 | [📖](./chapters/12-functions/) | [▶](https://colab.research.google.com/github/wjweng/python-notes/blob/main/notebooks/12-functions.ipynb) | [⚡](https://wjweng.github.io/python-notes/web/12-functions.html) |
| 13 | 字典 | [📖](./chapters/13-dictionaries/) | [▶](https://colab.research.google.com/github/wjweng/python-notes/blob/main/notebooks/13-dictionaries.ipynb) | [⚡](https://wjweng.github.io/python-notes/web/13-dictionaries.html) |

<!-- chapters:end -->

## 這個 repo 怎麼運作

`chapters/` 是唯一的內容來源，其餘都由腳本產生：

```bash
python3 tools/build_cover.py      # 章節封面 PNG
python3 tools/build_flowchart.py  # figures/flowcharts.json → 流程圖 PNG
python3 tools/build_memory.py     # figures/memory.json → 記憶體示意圖 PNG（變數 → 串列的箭頭圖）
python3 tools/build_notebook.py   # Colab notebook
python3 tools/build_web.py        # Pyodide 互動頁
python3 tools/build_vocus.py      # 方格子專用版（連結已換成方格子網址，從這一頁複製貼上）
```

`notebooks/`、`web/`、`vocus/` 底下的檔案不要手動編輯，重跑腳本會覆蓋。

產生之後的兩道檢查：

```bash
uv run --with playwright python tools/check_web.py [NN]   # 網頁版每一段都能單獨執行、輸出與本機相同
python3 tools/check_vocus.py NN <文章網址>                 # 方格子上的文章與原稿一致
```

## 命名規則

**repo 裡的資料夾與檔名一律英文小寫 slug**（`01-environment-setup`），內容維持中文。
路徑會變成 GitHub Pages 網址、Colab 連結與 CI 的 glob，中文在這些地方會被 encode 成一長串亂碼。

章節資料夾是 `NN-topic`，slug 取**主題**不是標題的翻譯——這樣日後改標題不必連帶改路徑。
`notebooks/`、`web/` 的檔名由 `chapters.json` 的 `dir` 自動衍生，改 `dir` 就好。

```bash
python3 tools/check_style.py    # 含命名檢查，違反會 exit 1
```

每次 push 時 CI 會逐支執行 `chapters/*/code/*.py`，確保筆記裡的程式碼都跑得動。
