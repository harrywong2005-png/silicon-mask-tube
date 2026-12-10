import os
import smtplib
from email.mime.text import MIMEText
from datetime import datetime
import feedparser
from duckduckgo_search import DDGS

SMTP_HOST = os.environ["SMTP_HOST"]
SMTP_PORT = int(os.environ["SMTP_PORT"])
SMTP_USER = os.environ["SMTP_USER"]
SMTP_PASS = os.environ["SMTP_PASS"]
MAIL_TO = os.environ["MAIL_TO"]

today = datetime.now().strftime("%Y-%m-%d")
subject = f"【Medical Silicon Daily Brief】{today}"

# 搜索词改成医用硅胶、面罩、医用塑胶
query = "医用硅胶 silicon 面罩 医用塑胶 行业新闻 新品 材料"
news_items = []
try:
    with DDGS() as ddgs:
        results = ddgs.text(query, max_results=8)
        for r in results:
            news_items.append(f"""
            <div style="padding:8px 0; border-bottom:1px solid #eee;">
                <a href="{r['href']}" style="color:#2b78e4; text-decoration:none;">{r['title']}</a>
                <div style="font-size:13px; color:#666; margin-top:4px;">{r['href']}</div>
            </div>
            """)
except Exception as e:
    news_items.append(f'<div style="color:red;">资讯获取异常：{e}</div>')

news_html = "\n".join(news_items)

html_body = f"""
<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<title>Medical Silicon Daily Brief</title>
<style>
    body {{ font-family: "Microsoft Yahei", Arial, sans-serif; background:#f7f8fa; margin:0; padding:20px; }}
    .container {{ max-width:700px; margin:0 auto; background:#fff; border-radius:12px; padding:24px; box-shadow: 0 2px 8px #00000010; }}
    .header {{ background:#1f2937; color:white; padding:16px 20px; border-radius:8px; margin-bottom:20px; }}
    h1 {{ margin:0; font-size:20px; }}
    .date {{ color:#cbd5e1; font-size:14px; margin-top:4px; }}
    .section-title {{ font-size:16px; font-weight:bold; color:#1f2937; margin-bottom:12px; padding-left:4px; border-left:4px solid #2b78e4; }}
    .footer {{ margin-top:24px; font-size:12px; color:#888; padding-top:12px; border-top:1px solid #eee; }}
</style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>医用材料每日简报</h1>
            <div class="date">日期：{today}</div>
        </div>

        <div class="section-title">行业资讯（医用硅胶 / 面罩 / 医用塑胶）</div>
        {news_html}

        <div class="footer">
            说明：资讯来自公开搜索结果，仅供行业参考，不构成采购、投资建议。
        </div>
    </div>
</body>
</html>
"""

msg = MIMEText(html_body, "html", "utf-8")
msg["Subject"] = subject
msg["From"] = f"Material Bot <{SMTP_USER}>"
msg["To"] = MAIL_TO

with smtplib.SMTP_SSL(SMTP_HOST, SMTP_PORT) as server:
    server.login(SMTP_USER, SMTP_PASS)
    server.send_message(msg)

print("✅ 医用材料简报邮件发送成功")
```
