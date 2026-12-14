import json
import re
import time
from pathlib import Path

import requests
from chompjs import parse_js_object

try:
    from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeoutError
except ImportError as exc:
    raise SystemExit("缺少 Playwright。请运行：python -m pip install playwright") from exc

RANKING_JS = "https://piccache.cnki.net/kdn/index/kns8s/nvsmscripts/min/nranking.min.js?v=12.9"
PDF_DIR = Path("pdfs")
PDF_DIR.mkdir(exist_ok=True)

#获取js数据
response = requests.get(RANKING_JS, timeout=20)
response.raise_for_status()
response.encoding = response.apparent_encoding
match = re.search(r"articleRecommendweek\s*=\s*(\[.*?\])\s*,\s*articleRecommendmonth", response.text, re.S)
if not match:
    raise RuntimeError("没有找到 articleRecommendweek 数组，榜单脚本可能已更新")

papers = parse_js_object(match.group(1))
result = []


def pause_if_verification(page):
    """发现可见的知网验证层时暂停，由用户手动完成。"""
    try:
        challenge = page.locator("#tCaptchaDyMainWrap")
        if challenge.count():
            shown = challenge.evaluate(
                "(el) => getComputedStyle(el).display !== 'none' "
                "&& getComputedStyle(el).visibility !== 'hidden' "
                "&& Number(getComputedStyle(el).opacity || 1) > 0"
            )
            if shown:
                input("检测到知网验证，请在 Edge 窗口手动完成；完成后回到这里按 Enter……")
                page.wait_for_timeout(1500)
    except Exception:
        pass


with sync_playwright() as p:
    browser = p.chromium.launch(channel="msedge", headless=False)
    context = browser.new_context(locale="zh-CN", accept_downloads=True)
    page = context.new_page()
    # 首页偶发断连时重试；若仍失败，允许检查网络后手动重试。
    for attempt in range(3):
        try:
            page.goto("https://kns.cnki.net/", wait_until="domcontentloaded", timeout=45000)
            break
        except Exception as exc:
            print(f"知网首页第 {attempt + 1} 次连接失败: {exc}")
            if attempt < 2:
                time.sleep(3)
            else:
                input("请检查网络或代理设置，确认 Edge 能访问知网后按 Enter 重试……")
                page.goto("https://kns.cnki.net/", wait_until="domcontentloaded", timeout=45000)
    print("Edge 已打开知网首页。若需要登录，请在浏览器中完成登录。")
    input("确认浏览器可访问知网后，回到此窗口按 Enter 开始……")

    for i, paper in enumerate(papers, 1):
        title = paper.get("title") or ""
        title_link = paper.get("titleLink") or ""
        print(f"[{i}/{len(papers)}] 正在获取: {title[:40]}...")
        abstract = "获取失败"
        pdf_status = "未尝试"
        pdf_path = None

        if not title_link:
            abstract = "无详情链接"
        else:
            try:
                nav_ok = False
                for nav_attempt in range(3):
                    try:
                        page.goto(title_link, wait_until="domcontentloaded", timeout=90000)
                        nav_ok = True
                        break
                    except Exception as nav_exc:
                        if "interrupted by another navigation" in str(nav_exc):
                            try:
                                page.wait_for_load_state("domcontentloaded", timeout=45000)
                                nav_ok = True
                                break
                            except Exception:
                                pass
                        print(f"  页面跳转第 {nav_attempt + 1}/3 次失败: {nav_exc}")
                        if nav_attempt < 2:
                            time.sleep(5)
                if not nav_ok:
                    raise RuntimeError("连续3次无法打开论文链接，已跳过该条")
                pause_if_verification(page)
                node = page.locator("#ChDivSummary")
                try:
                    node.wait_for(state="attached", timeout=12000)
                    abstract = (node.text_content(timeout=5000) or "").strip() or "摘要节点为空"
                except PlaywrightTimeoutError:
                    body = page.locator("body").inner_text(timeout=5000)
                    abstract = "链接未找到相关数据" if "未找到相关数据" in body else "页面未显示摘要"
                    print(f"  页面标题: {page.title()}")
                    print(f"  当前地址: {page.url}")
                    print(f"  页面提示: {body[:200]}")

                pdf_button = page.locator("a#pdfDown:visible").first
                try:
                    if pdf_button.count() and pdf_button.is_visible():
                        with page.expect_download(timeout=20000) as download_wait:
                            pdf_button.click(timeout=10000)
                        download = download_wait.value
                        safe_title = re.sub(r'[<>:"/\\|?*]+', "_", title).strip(" ._") or f"paper_{i}"
                        suggested = download.suggested_filename or f"{safe_title}.pdf"
                        if not suggested.lower().endswith(".pdf"):
                            suggested += ".pdf"
                        target_path = PDF_DIR / f"{i:02d}_{safe_title}_{suggested}"
                        download.save_as(str(target_path))
                        pdf_status = "已下载"
                        pdf_path = str(target_path)
                        print(f"  PDF已保存: {pdf_path}")
                    else:
                        pdf_status = "页面没有可用的PDF下载按钮"
                except PlaywrightTimeoutError:
                    pdf_status = "未触发下载；可能需要登录、权限或在知网页面完成订购"
                    print(f"  PDF未下载: {pdf_status}")
                except Exception as exc:
                    pdf_status = f"下载失败: {exc}"
                    print(f"  PDF下载失败: {exc}")

            except Exception as exc:
                abstract = f"请求失败: {exc}"
                print(f"  请求失败: {exc}")

        result.append({
            "title": title,
            "source": paper.get("source"),
            "firstAuthor": paper.get("firstAuthor"),
            "paper_abstract": abstract,
            "pdf_download": pdf_status,
            "pdf_path": pdf_path,
            "titleLink": title_link,
        })
        with open("result.json", "w", encoding="utf-8") as checkpoint:
            json.dump(result, checkpoint, ensure_ascii=False, indent=4)
        time.sleep(4)

    browser.close()

with open("result.json", "w", encoding="utf-8") as f:
    json.dump(result, f, ensure_ascii=False, indent=4)
print(f"已保存 {len(result)} 条榜单数据到 result.json")
