import tkinter as tk
from tkinter import ttk, filedialog, messagebox

from pdf_split import split_pdf
from pdf_merge import merge_pdfs


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("PDF 分割・統合ツール")
        self.resizable(False, False)

        notebook = ttk.Notebook(self)
        notebook.pack(fill="both", expand=True, padx=10, pady=10)

        split_frame = ttk.Frame(notebook, padding=15)
        merge_frame = ttk.Frame(notebook, padding=15)

        notebook.add(split_frame, text="  分割  ")
        notebook.add(merge_frame, text="  統合  ")

        self._build_split_tab(split_frame)
        self._build_merge_tab(merge_frame)

    # ------------------------------------------------------------------
    # 分割タブ
    # ------------------------------------------------------------------

    def _build_split_tab(self, parent: ttk.Frame) -> None:
        self._split_src = tk.StringVar()
        self._split_dest = tk.StringVar()

        # PDF ファイル選択
        ttk.Label(parent, text="PDF ファイル選択:").grid(
            row=0, column=0, sticky="w", pady=(0, 4)
        )
        ttk.Entry(parent, textvariable=self._split_src, width=45).grid(
            row=1, column=0, sticky="ew", padx=(0, 6)
        )
        ttk.Button(parent, text="参照...", command=self._browse_split_src).grid(
            row=1, column=1
        )

        # 保存先フォルダ
        ttk.Label(parent, text="保存先フォルダ:").grid(
            row=2, column=0, sticky="w", pady=(12, 4)
        )
        ttk.Entry(parent, textvariable=self._split_dest, width=45).grid(
            row=3, column=0, sticky="ew", padx=(0, 6)
        )
        ttk.Button(parent, text="参照...", command=self._browse_split_dest).grid(
            row=3, column=1
        )

        # 実行ボタン
        ttk.Button(parent, text="分割実行", command=self._on_split_execute).grid(
            row=4, column=0, columnspan=2, sticky="e", pady=(20, 0)
        )

        parent.columnconfigure(0, weight=1)

    def _browse_split_src(self) -> None:
        path = filedialog.askopenfilename(
            title="PDFファイルを選択",
            filetypes=[("PDF ファイル", "*.pdf")],
        )
        if path:
            self._split_src.set(path)

    def _browse_split_dest(self) -> None:
        path = filedialog.askdirectory(title="保存先フォルダを選択")
        if path:
            self._split_dest.set(path)

    def _on_split_execute(self) -> None:
        src = self._split_src.get().strip()
        dest = self._split_dest.get().strip()

        if not src:
            messagebox.showerror("エラー", "PDFファイルを選択してください。")
            return
        if not dest:
            messagebox.showerror("エラー", "保存先フォルダを選択してください。")
            return

        try:
            total = split_pdf(src, dest)
            messagebox.showinfo(
                "完了", f"分割完了: {total} ページを {total} ファイルに分割しました。"
            )
        except FileNotFoundError:
            messagebox.showerror("エラー", "指定したPDFファイルが見つかりません。")
        except Exception as e:
            messagebox.showerror("エラー", f"分割中にエラーが発生しました。\n{e}")

    # ------------------------------------------------------------------
    # 統合タブ
    # ------------------------------------------------------------------

    def _build_merge_tab(self, parent: ttk.Frame) -> None:
        self._merge_dest = tk.StringVar()
        self._merge_output_name = tk.StringVar()

        # ファイル一覧ラベル
        ttk.Label(parent, text="PDF ファイル一覧:").grid(
            row=0, column=0, columnspan=2, sticky="w", pady=(0, 4)
        )

        # リストボックス + スクロールバー
        list_frame = ttk.Frame(parent)
        list_frame.grid(row=1, column=0, columnspan=2, sticky="ew")

        scrollbar = ttk.Scrollbar(list_frame, orient="vertical")
        self._merge_listbox = tk.Listbox(
            list_frame,
            selectmode="single",
            yscrollcommand=scrollbar.set,
            width=52,
            height=8,
        )
        scrollbar.config(command=self._merge_listbox.yview)
        self._merge_listbox.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # ファイル追加・削除ボタン
        btn_frame = ttk.Frame(parent)
        btn_frame.grid(row=2, column=0, columnspan=2, sticky="w", pady=(6, 0))
        ttk.Button(btn_frame, text="ファイル追加", command=self._add_merge_file).pack(
            side="left", padx=(0, 6)
        )
        ttk.Button(btn_frame, text="選択を削除", command=self._remove_merge_file).pack(
            side="left"
        )

        # 出力ファイル名
        ttk.Label(parent, text="出力ファイル名:").grid(
            row=3, column=0, sticky="w", pady=(12, 4)
        )
        name_frame = ttk.Frame(parent)
        name_frame.grid(row=4, column=0, columnspan=2, sticky="ew")
        ttk.Entry(name_frame, textvariable=self._merge_output_name, width=40).pack(
            side="left"
        )
        ttk.Label(name_frame, text=".pdf").pack(side="left", padx=(2, 0))

        # 保存先フォルダ
        ttk.Label(parent, text="保存先フォルダ:").grid(
            row=5, column=0, sticky="w", pady=(12, 4)
        )
        dest_frame = ttk.Frame(parent)
        dest_frame.grid(row=6, column=0, columnspan=2, sticky="ew")
        ttk.Entry(dest_frame, textvariable=self._merge_dest, width=45).pack(
            side="left", padx=(0, 6)
        )
        ttk.Button(dest_frame, text="参照...", command=self._browse_merge_dest).pack(
            side="left"
        )

        # 実行ボタン
        ttk.Button(parent, text="統合実行", command=self._on_merge_execute).grid(
            row=7, column=0, columnspan=2, sticky="e", pady=(20, 0)
        )

        parent.columnconfigure(0, weight=1)

    def _add_merge_file(self) -> None:
        paths = filedialog.askopenfilenames(
            title="PDFファイルを選択",
            filetypes=[("PDF ファイル", "*.pdf")],
        )
        for path in paths:
            self._merge_listbox.insert(tk.END, path)

    def _remove_merge_file(self) -> None:
        selection = self._merge_listbox.curselection()
        if selection:
            self._merge_listbox.delete(selection[0])

    def _browse_merge_dest(self) -> None:
        path = filedialog.askdirectory(title="保存先フォルダを選択")
        if path:
            self._merge_dest.set(path)

    def _on_merge_execute(self) -> None:
        src_paths = list(self._merge_listbox.get(0, tk.END))
        output_name = self._merge_output_name.get().strip()
        dest = self._merge_dest.get().strip()

        if len(src_paths) < 2:
            messagebox.showerror("エラー", "PDFファイルを2つ以上追加してください。")
            return
        if not output_name:
            messagebox.showerror("エラー", "出力ファイル名を入力してください。")
            return
        if not dest:
            messagebox.showerror("エラー", "保存先フォルダを選択してください。")
            return

        try:
            output_path = merge_pdfs(src_paths, dest, output_name)
            messagebox.showinfo(
                "完了",
                f"統合完了: {len(src_paths)} ファイルを {output_name}.pdf に統合しました。\n保存先: {output_path}",
            )
        except FileNotFoundError as e:
            messagebox.showerror("エラー", f"ファイルが見つかりません。\n{e}")
        except Exception as e:
            messagebox.showerror("エラー", f"統合中にエラーが発生しました。\n{e}")
