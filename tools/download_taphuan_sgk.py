"""Download official KNTT SGK books (Grades 6-12) from taphuan.nxbgd.vn into sgk/khoi_<lop>/<unit>/.

Assembles the official high-resolution page images published on NXBGDVN's public taphuan.nxbgd.vn
reader into clean multi-page PDF files (`SGK <Title> - KNTT.pdf`) matching the repo's exact layout.

Usage:
    python tools/download_taphuan_sgk.py --wave 1
    python tools/download_taphuan_sgk.py --wave 2
    python tools/download_taphuan_sgk.py --wave 3
    python tools/download_taphuan_sgk.py --unit cong_nghe_6
    python tools/download_taphuan_sgk.py --list
"""

from __future__ import annotations

import argparse
import os
import re
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parents[1]
SGK_DIR = ROOT / "sgk"
STANDARD_WIDTH_PT = 538.58  # 19 cm standard KNTT textbook width in PDF points

# Complete 80-book official KNTT minor-subject manifest (Grades 6-12) from taphuan.nxbgd.vn
# Each entry: (wave, grade, unit, pdf_filename, taphuan_detail_slug)
MANIFEST: list[tuple[int, int, str, str, str]] = [
    # --- WAVE 1: Công nghệ (6-12, 13 books) + GDQP-AN (10-12, 3 books) = 16 books ---
    (1, 6, "cong_nghe_6", "SGK Cong nghe 6 - KNTT.pdf", "cong-nghe-6-939805183.939805183"),
    (1, 7, "cong_nghe_7", "SGK Cong nghe 7 - KNTT.pdf", "cong-nghe-7-939937878.939937878"),
    (1, 8, "cong_nghe_8", "SGK Cong nghe 8 - KNTT.pdf", "cong-nghe-8-940217961.940217961"),
    (1, 9, "cong_nghe_dinh_huong_9", "SGK Cong nghe 9 Dinh huong nghe nghiep - KNTT.pdf", "cong-nghe-9-dinh-huong-nghe-nghiep-940004971.940004971"),
    (1, 9, "cong_nghe_che_bien_thuc_pham_9", "SGK Cong nghe 9 Che bien thuc pham - KNTT.pdf", "cong-nghe-9-trai-nghiem-nghe-nghiep-mo-dun-che-bien-thuc-pham-939807410.939807410"),
    (1, 9, "cong_nghe_lap_dat_mang_dien_9", "SGK Cong nghe 9 Lap dat mang dien trong nha - KNTT.pdf", "cong-nghe-9-trai-nghiem-nghe-nghiep-mo-dun-lap-dat-mang-dien-trong-nha-939896858.939896858"),
    (1, 9, "cong_nghe_trong_cay_an_qua_9", "SGK Cong nghe 9 Trong cay an qua - KNTT.pdf", "cong-nghe-9-trai-nghiem-nghe-nghiep-mo-dun-trong-cay-an-qua-939760470.939760470"),
    (1, 10, "cong_nghe_thiet_ke_10", "SGK Cong nghe 10 Thiet ke va cong nghe - KNTT.pdf", "cong-nghe-10-thiet-ke-va-cong-nghe-939889637.939889637"),
    (1, 10, "cong_nghe_trong_trot_10", "SGK Cong nghe 10 Cong nghe trong trot - KNTT.pdf", "cong-nghe-10-cong-nghe-trong-trot-939898978.939898978"),
    (1, 11, "cong_nghe_co_khi_11", "SGK Cong nghe 11 Cong nghe co khi - KNTT.pdf", "cong-nghe-11-cong-nghe-co-khi-940009956.940009956"),
    (1, 11, "cong_nghe_chan_nuoi_11", "SGK Cong nghe 11 Cong nghe chan nuoi - KNTT.pdf", "cong-nghe-11-cong-nghe-chan-nuoi-939887395.939887395"),
    (1, 12, "cong_nghe_dien_dien_tu_12", "SGK Cong nghe 12 Cong nghe dien dien tu - KNTT.pdf", "cong-nghe-12-cong-nghe-dien-dien-tu-940164770.940164770"),
    (1, 12, "cong_nghe_lam_nghiep_thuy_san_12", "SGK Cong nghe 12 Lam nghiep Thuy san - KNTT.pdf", "cong-nghe-12-lam-nghiep-thuy-san-939841541.939841541"),
    (1, 10, "gdqpan_10", "SGK Giao duc quoc phong va an ninh 10 - KNTT.pdf", "giao-duc-quoc-phong-va-an-ninh-10-939849687.939849687"),
    (1, 11, "gdqpan_11", "SGK Giao duc quoc phong va an ninh 11 - KNTT.pdf", "giao-duc-quoc-phong-va-an-ninh-11-940030399.940030399"),
    (1, 12, "gdqpan_12", "SGK Giao duc quoc phong va an ninh 12 - KNTT.pdf", "giao-duc-quoc-phong-va-an-ninh-12-940230101.940230101"),

    # --- WAVE 2: Âm nhạc (6-12, 7 books) + HĐTN, hướng nghiệp (6-12, 7 books) = 14 books ---
    (2, 6, "am_nhac_6", "SGK Am nhac 6 - KNTT.pdf", "am-nhac-6-940091757.940091757"),
    (2, 7, "am_nhac_7", "SGK Am nhac 7 - KNTT.pdf", "am-nhac-7-939707982.939707982"),
    (2, 8, "am_nhac_8", "SGK Am nhac 8 - KNTT.pdf", "am-nhac-8-940046493.940046493"),
    (2, 9, "am_nhac_9", "SGK Am nhac 9 - KNTT.pdf", "am-nhac-9-939981728.939981728"),
    (2, 10, "am_nhac_10", "SGK Am nhac 10 - KNTT.pdf", "am-nhac-10-939771442.939771442"),
    (2, 11, "am_nhac_11", "SGK Am nhac 11 - KNTT.pdf", "am-nhac-11-939729914.939729914"),
    (2, 12, "am_nhac_12", "SGK Am nhac 12 - KNTT.pdf", "am-nhac-12-939873715.939873715"),
    (2, 6, "hdtn_6", "SGK Hoat dong trai nghiem huong nghiep 6 - KNTT.pdf", "hoat-dong-trai-nghiem-huong-nghiep-6-939868182.939868182"),
    (2, 7, "hdtn_7", "SGK Hoat dong trai nghiem huong nghiep 7 - KNTT.pdf", "hoat-dong-trai-nghiem-huong-nghiep-7-939714263.939714263"),
    (2, 8, "hdtn_8", "SGK Hoat dong trai nghiem huong nghiep 8 - KNTT.pdf", "hoat-dong-trai-nghiem-huong-nghiep-8-940117345.940117345"),
    (2, 9, "hdtn_9", "SGK Hoat dong trai nghiem huong nghiep 9 - KNTT.pdf", "hoat-dong-trai-nghiem-huong-nghiep-9-939857287.939857287"),
    (2, 10, "hdtn_10", "SGK Hoat dong trai nghiem huong nghiep 10 - KNTT.pdf", "hoat-dong-trai-nghiem-huong-nghiep-10-939844996.939844996"),
    (2, 11, "hdtn_11", "SGK Hoat dong trai nghiem huong nghiep 11 - KNTT.pdf", "hoat-dong-trai-nghiem-huong-nghiep-11-939822388.939822388"),
    (2, 12, "hdtn_12", "SGK Hoat dong trai nghiem huong nghiep 12 - KNTT.pdf", "hoat-dong-trai-nghiem-huong-nghiep-12-939786149.939786149"),

    # --- WAVE 3: GDTC (6-12, 16 books) + Mĩ thuật (6-12, 34 books) = 50 books ---
    (3, 6, "gdtc_6", "SGK Giao duc the chat 6 - KNTT.pdf", "giao-duc-the-chat-6-939723516.939723516"),
    (3, 7, "gdtc_7", "SGK Giao duc the chat 7 - KNTT.pdf", "giao-duc-the-chat-7-940072159.940072159"),
    (3, 8, "gdtc_8", "SGK Giao duc the chat 8 - KNTT.pdf", "giao-duc-the-chat-8-939712436.939712436"),
    (3, 9, "gdtc_9", "SGK Giao duc the chat 9 - KNTT.pdf", "giao-duc-the-chat-9-940064747.940064747"),
    (3, 10, "gdtc_bong_chuyen_10", "SGK Giao duc the chat 10 Bong chuyen - KNTT.pdf", "giao-duc-the-chat-10-bong-chuyen-940086281.940086281"),
    (3, 10, "gdtc_bong_da_10", "SGK Giao duc the chat 10 Bong da - KNTT.pdf", "giao-duc-the-chat-10-bong-da-939965413.939965413"),
    (3, 10, "gdtc_bong_ro_10", "SGK Giao duc the chat 10 Bong ro - KNTT.pdf", "giao-duc-the-chat-10-bong-ro-940214559.940214559"),
    (3, 10, "gdtc_cau_long_10", "SGK Giao duc the chat 10 Cau long - KNTT.pdf", "giao-duc-the-chat-10-cau-long-939840876.939840876"),
    (3, 11, "gdtc_bong_chuyen_11", "SGK Giao duc the chat 11 Bong chuyen - KNTT.pdf", "giao-duc-the-chat-11-bong-chuyen-939847962.939847962"),
    (3, 11, "gdtc_bong_da_11", "SGK Giao duc the chat 11 Bong da - KNTT.pdf", "giao-duc-the-chat-11-bong-da-940098889.940098889"),
    (3, 11, "gdtc_bong_ro_11", "SGK Giao duc the chat 11 Bong ro - KNTT.pdf", "giao-duc-the-chat-11-bong-ro-940118488.940118488"),
    (3, 11, "gdtc_cau_long_11", "SGK Giao duc the chat 11 Cau long - KNTT.pdf", "giao-duc-the-chat-11-cau-long-940017133.940017133"),
    (3, 12, "gdtc_bong_chuyen_12", "SGK Giao duc the chat 12 Bong chuyen - KNTT.pdf", "giao-duc-the-chat-12-bong-chuyen-939888783.939888783"),
    (3, 12, "gdtc_bong_da_12", "SGK Giao duc the chat 12 Bong da - KNTT.pdf", "giao-duc-the-chat-12-bong-da-940200707.940200707"),
    (3, 12, "gdtc_bong_ro_12", "SGK Giao duc the chat 12 Bong ro - KNTT.pdf", "giao-duc-the-chat-12-bong-ro-939979243.939979243"),
    (3, 12, "gdtc_cau_long_12", "SGK Giao duc the chat 12 Cau long - KNTT.pdf", "giao-duc-the-chat-12-cau-long-939975705.939975705"),
    (3, 6, "mi_thuat_6", "SGK Mi thuat 6 - KNTT.pdf", "mi-thuat-6-940157705.940157705"),
    (3, 7, "mi_thuat_7", "SGK Mi thuat 7 - KNTT.pdf", "mi-thuat-7-939796786.939796786"),
    (3, 8, "mi_thuat_8", "SGK Mi thuat 8 - KNTT.pdf", "mi-thuat-8-940167927.940167927"),
    (3, 9, "mi_thuat_9", "SGK Mi thuat 9 - KNTT.pdf", "mi-thuat-9-940000749.940000749"),
    (3, 10, "mi_thuat_dieu_khac_10", "SGK Mi thuat 10 Dieu khac - KNTT.pdf", "mi-thuat-10-dieu-khac-940015557.940015557"),
    (3, 10, "mi_thuat_do_hoa_tranh_in_10", "SGK Mi thuat 10 Do hoa tranh in - KNTT.pdf", "mi-thuat-10-do-hoa-tranh-in-939717287.939717287"),
    (3, 10, "mi_thuat_hoi_hoa_10", "SGK Mi thuat 10 Hoi hoa - KNTT.pdf", "mi-thuat-10-hoi-hoa-939726206.939726206"),
    (3, 10, "mi_thuat_kien_truc_10", "SGK Mi thuat 10 Kien truc - KNTT.pdf", "mi-thuat-10-kien-truc-939780330.939780330"),
    (3, 10, "mi_thuat_li_luan_lich_su_10", "SGK Mi thuat 10 Li luan va lich su mi thuat - KNTT.pdf", "mi-thuat-10-li-luan-va-lich-su-mi-thuat-940233701.940233701"),
    (3, 10, "mi_thuat_thiet_ke_cong_nghiep_10", "SGK Mi thuat 10 Thiet ke cong nghiep - KNTT.pdf", "mi-thuat-10-thiet-ke-cong-nghiep-940194533.940194533"),
    (3, 10, "mi_thuat_thiet_ke_do_hoa_10", "SGK Mi thuat 10 Thiet ke do hoa - KNTT.pdf", "mi-thuat-10-thiet-ke-do-hoa-939884772.939884772"),
    (3, 10, "mi_thuat_da_phuong_tien_10", "SGK Mi thuat 10 Thiet ke mi thuat da phuong tien - KNTT.pdf", "mi-thuat-10-thiet-ke-mi-thuat-da-phuong-tien-940045194.940045194"),
    (3, 10, "mi_thuat_san_khau_dien_anh_10", "SGK Mi thuat 10 Thiet ke mi thuat san khau dien anh - KNTT.pdf", "mi-thuat-10-thiet-ke-mi-thuat-san-khau-dien-anh-939925550.939925550"),
    (3, 10, "mi_thuat_thoi_trang_10", "SGK Mi thuat 10 Thiet ke thoi trang - KNTT.pdf", "mi-thuat-10-thiet-ke-thoi-trang-940054313.940054313"),
    (3, 11, "mi_thuat_dieu_khac_11", "SGK Mi thuat 11 Dieu khac - KNTT.pdf", "mi-thuat-11-dieu-khac-939845838.939845838"),
    (3, 11, "mi_thuat_do_hoa_tranh_in_11", "SGK Mi thuat 11 Do hoa tranh in - KNTT.pdf", "mi-thuat-11-do-hoa-tranh-in-940116512.940116512"),
    (3, 11, "mi_thuat_hoi_hoa_11", "SGK Mi thuat 11 Hoi hoa - KNTT.pdf", "mi-thuat-11-hoi-hoa-939711591.939711591"),
    (3, 11, "mi_thuat_kien_truc_11", "SGK Mi thuat 11 Kien truc - KNTT.pdf", "mi-thuat-11-kien-truc-939864964.939864964"),
    (3, 11, "mi_thuat_li_luan_lich_su_11", "SGK Mi thuat 11 Li luan va lich su mi thuat - KNTT.pdf", "mi-thuat-11-li-luan-va-lich-su-mi-thuat-940025329.940025329"),
    (3, 11, "mi_thuat_thiet_ke_cong_nghiep_11", "SGK Mi thuat 11 Thiet ke cong nghiep - KNTT.pdf", "mi-thuat-11-thiet-ke-cong-nghiep-939838110.939838110"),
    (3, 11, "mi_thuat_thiet_ke_do_hoa_11", "SGK Mi thuat 11 Thiet ke do hoa - KNTT.pdf", "mi-thuat-11-thiet-ke-do-hoa-940243759.940243759"),
    (3, 11, "mi_thuat_da_phuong_tien_11", "SGK Mi thuat 11 Thiet ke mi thuat da phuong tien - KNTT.pdf", "mi-thuat-11-thiet-ke-mi-thuat-da-phuong-tien-939974866.939974866"),
    (3, 11, "mi_thuat_san_khau_dien_anh_11", "SGK Mi thuat 11 Thiet ke mi thuat san khau dien anh - KNTT.pdf", "mi-thuat-11-thiet-ke-mi-thuat-san-khau-dien-anh-940035381.940035381"),
    (3, 11, "mi_thuat_thoi_trang_11", "SGK Mi thuat 11 Thiet ke thoi trang - KNTT.pdf", "mi-thuat-11-thiet-ke-thoi-trang-940007740.940007740"),
    (3, 12, "mi_thuat_dieu_khac_12", "SGK Mi thuat 12 Dieu khac - KNTT.pdf", "mi-thuat-12-dieu-khac-940039252.940039252"),
    (3, 12, "mi_thuat_do_hoa_tranh_in_12", "SGK Mi thuat 12 Do hoa tranh in - KNTT.pdf", "mi-thuat-12-do-hoa-tranh-in-939938973.939938973"),
    (3, 12, "mi_thuat_hoi_hoa_12", "SGK Mi thuat 12 Hoi hoa - KNTT.pdf", "mi-thuat-12-hoi-hoa-940138186.940138186"),
    (3, 12, "mi_thuat_kien_truc_12", "SGK Mi thuat 12 Kien truc - KNTT.pdf", "mi-thuat-12-kien-truc-939899475.939899475"),
    (3, 12, "mi_thuat_li_luan_lich_su_12", "SGK Mi thuat 12 Li luan va lich su mi thuat - KNTT.pdf", "mi-thuat-12-li-luan-va-lich-su-mi-thuat-939911873.939911873"),
    (3, 12, "mi_thuat_thiet_ke_cong_nghiep_12", "SGK Mi thuat 12 Thiet ke cong nghiep - KNTT.pdf", "mi-thuat-12-thiet-ke-cong-nghiep-939973899.939973899"),
    (3, 12, "mi_thuat_thiet_ke_do_hoa_12", "SGK Mi thuat 12 Thiet ke do hoa - KNTT.pdf", "mi-thuat-12-thiet-ke-do-hoa-939946419.939946419"),
    (3, 12, "mi_thuat_da_phuong_tien_12", "SGK Mi thuat 12 Thiet ke mi thuat da phuong tien - KNTT.pdf", "mi-thuat-12-thiet-ke-mi-thuat-da-phuong-tien-939929712.939929712"),
    (3, 12, "mi_thuat_san_khau_dien_anh_12", "SGK Mi thuat 12 Thiet ke mi thuat san khau dien anh - KNTT.pdf", "mi-thuat-12-thiet-ke-mi-thuat-san-khau-dien-anh-940031964.940031964"),
    (3, 12, "mi_thuat_thoi_trang_12", "SGK Mi thuat 12 Thiet ke thoi trang - KNTT.pdf", "mi-thuat-12-thiet-ke-thoi-trang-939737332.939737332"),
]


def fetch_bytes(url: str, retries: int = 4) -> bytes:
    last_err: Exception | None = None
    for attempt in range(1, retries + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"})
            with urllib.request.urlopen(req, timeout=30) as resp:
                return resp.read()
        except Exception as exc:
            last_err = exc
            time.sleep(0.8 * attempt)
    raise RuntimeError(f"Failed fetching {url}: {last_err}")


def fetch_text(url: str) -> str:
    return fetch_bytes(url).decode("utf-8", errors="ignore")


def resolve_sgk_page_urls(detail_slug: str) -> tuple[str, list[str]]:
    detail_url = f"https://taphuan.nxbgd.vn/tap-huan/chi-tiet-sach/{detail_slug}"
    detail_html = fetch_text(detail_url)
    doc_links = list(dict.fromkeys(re.findall(r"https://taphuan\.nxbgd\.vn/tap-huan/doc-sach/[^\s\"'<>]+", detail_html)))
    sgk_links = [x for x in doc_links if "/sgk-" in x.lower()]
    if not sgk_links:
        # Some books on taphuan omit `sgk-` prefix in doc-sach slug; exclude sgv/sbt/vbt/tai-lieu
        sgk_links = [
            x
            for x in doc_links
            if not any(bad in x.lower() for bad in ("/sgv-", "/sbt-", "/vbt-", "/tai-lieu-", "/sach-giao-vien", "/sach-bai-tap"))
        ]
    if not sgk_links:
        raise RuntimeError(f"No SGK doc-sach link found on {detail_url} (all links: {doc_links})")

    reader_url = sgk_links[0]
    reader_html = fetch_text(reader_url)
    imgs = list(
        dict.fromkeys(
            re.findall(
                r'<img[^>]+(?:src|data-src)=["\'](https://taphuan\.nxbgd\.vn/storage/upload/[^"\']+\.(?:png|jpg|jpeg|webp))["\']',
                reader_html,
                re.I,
            )
        )
    )
    if not imgs:
        raise RuntimeError(f"No page images found on {reader_url}")
    return reader_url, imgs


def download_book(grade: int, unit: str, pdf_name: str, detail_slug: str, *, force: bool = False, workers: int = 10) -> tuple[Path, int]:
    out_dir = SGK_DIR / f"khoi_{grade}" / unit
    out_dir.mkdir(parents=True, exist_ok=True)
    out_pdf = out_dir / pdf_name

    if out_pdf.exists() and not force:
        try:
            doc = pymupdf.open(out_pdf)
            n = doc.page_count
            doc.close()
            if n >= 10:
                print(f"[SKIP] {unit}: {pdf_name} already exists ({n} pages)")
                return out_pdf, n
        except Exception:
            pass

    t0 = time.time()
    reader_url, page_urls = resolve_sgk_page_urls(detail_slug)
    print(f"[GET ] {unit}: {len(page_urls)} pages from {reader_url}")

    page_blobs: list[bytes | None] = [None] * len(page_urls)
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futs = {pool.submit(fetch_bytes, u): idx for idx, u in enumerate(page_urls)}
        done = 0
        for fut in as_completed(futs):
            idx = futs[fut]
            page_blobs[idx] = fut.result()
            done += 1
            if done % 40 == 0 or done == len(page_urls):
                print(f"       {unit}: downloaded {done}/{len(page_urls)} pages ({time.time() - t0:.1f}s)")

    doc = pymupdf.open()
    for idx, blob in enumerate(page_blobs):
        assert blob is not None
        pix = pymupdf.Pixmap(blob)
        w_pt = STANDARD_WIDTH_PT
        h_pt = round(STANDARD_WIDTH_PT * (pix.height / pix.width), 2)
        page = doc.new_page(width=w_pt, height=h_pt)
        page.insert_image(page.rect, stream=blob)
        pix = None

    tmp_pdf = out_pdf.with_suffix(".pdf.tmp")
    doc.save(tmp_pdf, deflate=True)
    n_pages = doc.page_count
    doc.close()
    os.replace(tmp_pdf, out_pdf)
    mb = out_pdf.stat().st_size / (1024 * 1024)
    print(f"[DONE] {unit}: saved {out_pdf.relative_to(ROOT)} ({n_pages} pages, {mb:.1f} MB, {time.time() - t0:.1f}s)")
    return out_pdf, n_pages


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Download official KNTT SGK books from taphuan.nxbgd.vn")
    ap.add_argument("--wave", type=int, choices=[1, 2, 3], help="Download all books in wave 1, 2, or 3")
    ap.add_argument("--unit", nargs="+", help="Download specific unit(s)")
    ap.add_argument("--force", action="store_true", help="Re-download even if PDF already exists")
    ap.add_argument("--workers", type=int, default=10, help="Concurrent image downloads per book")
    ap.add_argument("--list", action="store_true", help="List all 80 books in manifest")
    args = ap.parse_args()

    if args.list:
        for w, g, u, fname, slug in MANIFEST:
            exists = (SGK_DIR / f"khoi_{g}" / u / fname).exists()
            print(f"W{w} | K{g:2d} | {u:34s} | {'OK' if exists else 'MISSING'} | {fname}")
        return 0

    targets = []
    if args.unit:
        wanted = set(args.unit)
        targets = [row for row in MANIFEST if row[2] in wanted]
        missing = wanted - {r[2] for r in targets}
        if missing:
            raise SystemExit(f"Unknown units: {sorted(missing)}")
    elif args.wave:
        targets = [row for row in MANIFEST if row[0] == args.wave]
    else:
        ap.error("Specify --wave 1|2|3, --unit <unit>, or --list")

    failed = []
    for _, g, u, fname, slug in targets:
        try:
            download_book(g, u, fname, slug, force=args.force, workers=args.workers)
        except Exception as exc:
            print(f"[FAIL] {u}: {exc}")
            failed.append((u, str(exc)))

    print(f"\nCompleted {len(targets) - len(failed)}/{len(targets)} books (failed: {len(failed)}).")
    if failed:
        for u, err in failed:
            print(f"  FAIL {u}: {err}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
