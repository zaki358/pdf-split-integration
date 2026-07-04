from pathlib import Path
from pypdf import PdfReader, PdfWriter


def split_pdf(src_path: str, dest_dir: str) -> int:
    """
    PDFを1ページずつ分割して保存する。

    Args:
        src_path: 分割元PDFファイルのパス
        dest_dir: 保存先フォルダのパス

    Returns:
        分割したページ数

    Raises:
        FileNotFoundError: src_path が存在しない場合
        Exception: PDF読み込み・書き込みに失敗した場合
    """
    src = Path(src_path)
    dest = Path(dest_dir)

    reader = PdfReader(str(src))
    total_pages = len(reader.pages)

    for i, page in enumerate(reader.pages):
        writer = PdfWriter()
        writer.add_page(page)

        output_name = f"{src.stem}_{i + 1:03d}.pdf"
        output_path = dest / output_name

        with open(output_path, "wb") as f:
            writer.write(f)

    return total_pages
