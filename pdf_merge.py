from pathlib import Path
from pypdf import PdfReader, PdfWriter


def merge_pdfs(src_paths: list[str], dest_dir: str, output_name: str) -> str:
    """
    複数のPDFを順番に結合して保存する。

    Args:
        src_paths: 結合するPDFファイルのパスリスト（順番通りに結合）
        dest_dir: 保存先フォルダのパス
        output_name: 出力ファイル名（拡張子なし）

    Returns:
        保存した出力ファイルの絶対パス

    Raises:
        FileNotFoundError: src_paths 内のファイルが存在しない場合
        Exception: PDF読み込み・書き込みに失敗した場合
    """
    dest = Path(dest_dir)
    output_path = dest / f"{output_name}.pdf"

    writer = PdfWriter()

    for src_path in src_paths:
        reader = PdfReader(str(src_path))
        for page in reader.pages:
            writer.add_page(page)

    with open(output_path, "wb") as f:
        writer.write(f)

    return str(output_path)
