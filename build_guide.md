# exe ビルド手順ガイド

`main.py`（PDF 分割・統合ツール）を配布用の単一実行ファイル (.exe) にする手順。

## 前提

- exe 化には **PyInstaller** を使う（tkinter は標準ライブラリ、`pypdf` を実行ファイルに同梱）。
- 開発環境: Python 3.14 / Windows。

## 手順

### 0. 依存の導入（初回のみ）

```bash
python -m pip install pyinstaller
python -m pip install pypdf    # 未導入の場合
python -m pip install pillow   # アイコン生成に使用（下記アイコン準備を行う場合）
```

### 1. アイコンの準備（任意 / 変更時のみ）

exe のアイコンには `.ico` ファイルが必要。`icon.png`（正方形のアプリアイコン画像）から
`make_icon.py` で外周の白を透明化しつつ `icon.ico` を生成する。

```bash
python make_icon.py
```

- 入力: `icon.png` → 出力: `icon.ico`（16〜256px マルチサイズ）, `icon_transparent.png`（確認用）。
- 四隅からのフラッドフィルで**外周に繋がった白と薄いグレー枠のみ**を透明化するため、内側の「PDF」等の白文字は残る。
- 別の元画像に差し替えるときは `icon.png` を置き換えて再実行する。白の残り／削れ過ぎがあれば `make_icon.py` の `THRESHOLD`（既定 205）を調整する。

### 2. ビルド実行（spec は使わず main.py から直接）

プロジェクトルート（このファイルがあるフォルダ）で実行する。`--icon=icon.ico` で exe にアイコンを埋め込む。

ASCII 名版:
```bash
python -m PyInstaller --onefile --windowed --icon=icon.ico --name "PDFTool" main.py
```

日本語名版:
```bash
python -m PyInstaller --onefile --windowed --icon=icon.ico --name "PDF分割統合ツール" main.py
```

- `--onefile` : 依存をまとめて単一 exe にする（配布はこの1ファイルだけで可）。
- `--windowed` : 実行時にコンソール窓を出さない（GUI アプリ用）。
- 生成物: `dist/PDFTool.exe` / `dist/PDF分割統合ツール.exe`。

> `--name` を変えて2回ビルドすると `dist/` に両方の exe が並ぶ。既存の同名ファイルは上書きされる。

### 3. 動作確認

`dist/` 内の exe をダブルクリックし、分割タブ／統合タブが開いて実際に PDF の分割・統合ができるか確認する。

## 注意点

- **既存の `.spec` は使わない**: リポジトリの `PDFTool.spec` / `PDF分割統合ツール.spec` は両方とも旧パス `C:/Users/barub/Project/test2/main.py` を参照している。プロジェクトが `test2` から移動済みのため、`pyinstaller <spec>` で流用すると失敗する。必ず上記のように `main.py` から新規ビルドする（正しいパスの spec が自動再生成される）。
- **クロスプラットフォーム**: PyInstaller は実行した OS 用の実行ファイルしか作れない。Mac/Linux 版が必要ならその OS 上で同じコマンドを実行する。
- **起動速度**: `--onefile` は起動時に一時展開するためやや遅い。気になる場合は `--onefile` を外すと `dist/PDFTool/` フォルダ一式（起動が速い）になる。
- **アイコンが古いまま表示される**: exe には正しく埋め込まれていても、Windows のアイコンキャッシュが原因で旧アイコンが表示されることがある。別フォルダにコピーする／少し時間を置く／エクスプローラーを再起動すると更新される。
- `build/` `dist/` `__pycache__/` はビルド中間・生成物。編集対象ではない。
