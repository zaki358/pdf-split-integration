# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

# PDF 分割・統合ツール

tkinter 製のデスクトップ GUI アプリ。PDF を1ページずつ分割、または複数 PDF を1つに統合する。個人利用向け。要件・設計は `requirements.md` / `basic_design.md` を参照。

## 実行・ビルド

```bash
python main.py                                    # 起動
python -m pip install pypdf                        # 唯一の外部依存（requirements.txt は無い）
python -m PyInstaller --onefile --windowed --name "PDFTool" main.py   # exe ビルド → dist/PDFTool.exe
```

Python 3.14 環境で開発・動作確認済み。自動テストは存在しない（テストフレームワーク未導入）。

## アーキテクチャ

3層構成で、**責務が層ごとに厳密に分離**されている。この分離を崩さないこと。

- **`main.py`** — エントリポイント。`App().mainloop()` を呼ぶだけ。
- **`app.py`** — `App(tk.Tk)`。GUI と**すべての入力バリデーション・エラーハンドリングの境界**。
  - `_build_split_tab` / `_build_merge_tab` でウィジェット配置、`_on_split_execute` / `_on_merge_execute` がイベントハンドラ。
  - ハンドラが未入力チェックを行い、コアロジックを `try/except` で包んで結果を `messagebox` で表示する。ユーザー向けエラーはすべてここで発生する。
- **`pdf_split.py` / `pdf_merge.py`** — 純粋な pypdf ロジック。**バリデーションも UI 依存も持たない**。パスを受け取り例外をそのまま送出する。GUI 抜きで単体テスト可能。
  - `split_pdf(src_path, dest_dir) -> int` : ページ数を返す。出力名は `{元ファイル名}_{連番:03d}.pdf`。
  - `merge_pdfs(src_paths, dest_dir, output_name) -> str` : 保存した絶対パスを返す。渡された順に結合。

新しい PDF 操作を足す場合もこのパターンを守る：純粋関数を `pdf_*.py` に追加し、バリデーション付きのハンドラを `app.py` に置く。

## 注意点（既知の落とし穴）

- **`.spec` ファイルは古い**：`PDFTool.spec` と `PDF分割統合ツール.spec` の2つが存在し、どちらも旧パス `C:/Users/barub/Project/test2/main.py` を指す（プロジェクトは `test2` から移動済み）。`--onefile` で新規ビルドし直す方が安全。`dist/` にも新旧2つの exe がある。
- `build/` `dist/` `__pycache__/` は PyInstaller 生成物。編集対象ではない。
- `basic_design.md` は非機能要件でクロスプラットフォームを謳うが、配布物 (exe) は Windows 専用。ロジック自体は OS 非依存。
