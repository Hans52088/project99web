from pathlib import Path
import json, re
from html import escape
from hashlib import sha256
stylesheet_version=sha256(Path("dist/style.css").read_bytes()).hexdigest()[:12]
releases=json.loads(Path("releases.json").read_text())

apps = [
    ('dayi', '易說輸入法', 'Dayi Talk', '0.8.6', 58, '用智慧大易或智慧注音連打整句，也能用語音輸入。', 'iOS 16 以上',
     [('放大預覽佈局', '長按內建或自訂佈局縮圖即可查看鍵位，關閉後保留原佈局。'), ('換機備份', '可勾選 Cloudflare 帳號 ID 與 API Token，以明文寫入配置檔。請勿分享檔案。'), ('離線聯想', '加入台灣常用詞，保留個人學習紀錄與自編接續詞。')],
     [('離線打字', '在 iPhone「設定」的「一般」中選擇「鍵盤」，再到鍵盤清單新增易說。輸入時用地球鍵切換到易說，就能使用大易四碼、智慧大易、智慧注音、倉頡、簡易或 Dayi English。智慧輸入時可用浮動列標點分段，再按空白一次送出。智慧大易也能點句中的字局部修正。'),
      ('讓語音辨識記住慣用詞', '在「語音設定」裡開啟「語音字典與輸出」，把常聽錯的詞設成替換規則。例如將「一說」換成「易說」，送出前再確認文字。'),
      ('自訂工具列', '把計算機、日期時間、復原輸入或剪貼簿放到工具列。打字時可以直接算出金額，再點「插入」帶入結果。')],
     '打字和切換輸入方案可離線使用。讀取系統剪貼簿需要開啟「允許完整取用」。使用 Groq 的 AI 整理功能需先設定金鑰，點選整理時會將文字傳送至 Groq。'),
    ('trail', '安心足跡', 'DayTrail', '0.9.40', 76, '專為長輩照護與孩童安全設計，透過足跡定位、到離提醒、服藥提醒與安心報平安，讓全家人的日常生活多一份安心。', 'iOS 17 以上',
     [('更新後恢復原有的 iCloud 共享', '更新 App 後，安心足跡會重新確認先前的授權。若手機暫時無法讀取資料，或定位權限仍待確認，App 會保留共享設定。你已主動停止的共享仍會維持關閉。'),
      ('記住家人頁的選擇', '家人頁會記住上一次選擇的共享方式。從舊版升級後，若先前沒有儲存這項偏好，第一次仍需自行選擇。')],
     [('長輩安心照護', '特別為年長者及有失智、迷路風險的長輩設計。當長輩外出後忘記回家的路，家人可透過經授權的最近位置與足跡紀錄，協助確認行蹤及尋找長輩。長輩簡易模式讓操作更直覺，並提供快速聯絡家人的方式。'),
      ('日常生活與安心報平安', '支援服藥、喝水、回診及定時報平安提醒。長輩可透過安心快報一鍵傳送「我很好，請放心」，需要協助時也能向已授權的家人送出訊息。服藥確認由本人登記，不能證明實際服用。'),
      ('孩童安心守護', '以孩童上下學及日常外出安全為設計方向，家長可設定住家、學校及接送地點的抵達和離開提醒，協助了解孩子是否平安抵達學校或返回家中。現階段兒少情境限成人使用虛構資料測試；實際使用前須完成監護同意與隱私審查。位置及到離提醒不能證明本人出席課程。'),
      ('家庭安心連結', '家人在知情同意並完成私人配對後，可依授權範圍查看最近位置、每日及歷史軌跡、電量與照護提醒，不必要求本人每次匯出資料。分享者可以管理及撤銷共享權限。'),
      ('每日足跡與行程回放', '開始記錄後，安心足跡會儲存定位點與電池取樣。在「歷程」選擇日期，即可查看地圖和依時間順序回放。家人可依授權查看行程；定位缺口及取樣誤差可能影響路線及里程。')],
     '請在本人知情同意下使用位置共享，並尊重長輩及孩童的隱私。定位權限、背景執行、裝置電量和網路狀況都可能影響更新速度與通知，提醒可能延遲或中斷。安心足跡是家庭照護輔助工具，無法保證防止走失，也無法取代緊急救援。')
]

pages = [('index', '首頁')] + [(a[0], a[1]) for a in apps] + [('tools', '實用網頁工具')]

def target(key):
    if key == "tools": return "index.html#web-tools"
    if key == "dayi": return "dayitalk/index.html"
    return "daytrail/index.html" if key == "trail" else key+".html"

def page(key, title, body):
    nav = ''.join(f'<a href="{target(slug)}"'+(' aria-current="page"' if slug == key else '')+f'>{label}</a>' for slug,label in pages)
    Path('dist', key+'.html').write_text(f'''<!doctype html>
<html lang="zh-Hant-TW">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}｜Project 99</title>
<link rel="icon" href="logo.svg">
<link rel="stylesheet" href="style.css?v={stylesheet_version}">
</head>
<body><div class="wrap">
<header><a class="brand" href="index.html"><img src="logo.svg" alt="">Project 99</a><nav aria-label="主要選單">{nav}</nav></header>
<main>{body}</main>
<footer>© Project 99<a href="index.html">回到首頁</a></footer>
</div></body></html>
''', encoding='utf-8')

def rows(items):
    return '\n'.join((f'<h3>{name}</h3><p>{content}</p>' if name else f'<p style="margin-block:1em">{content}</p>') for name,content in items)

cards = ''
for key,name,en,v,build,summary,ios,updates,features,note in apps:
    if key in releases:
        data=releases[key]
        v,build=data["version"],data["build"]
        assert re.fullmatch(r"\d+\.\d+\.\d+",v) and type(build)==int
        updates=[("",escape(note)) for note in data["notes"]]
    folder="dayitalk" if key=="dayi" else "daytrail"
    guidepage=Path("dist",folder,"index.html")
    content=re.sub(r'<a data-release="[^"]+".*?</a>',"",guidepage.read_text())
    link=f'<a data-release="{key}" href="../{key}.html" style="display:block;text-align:center;padding:12px;background:#e4f6f6;color:#095264;font:600 15px system-ui">v{v} · Build {build}　查看更新內容</a>'
    guidepage.write_text(content.replace('</header>','</header>'+link,1))
    badge = '操作指南' if key in ('trail','dayi') else '開發中'
    action = '查看圖解指南' if key in ('trail','dayi') else '查看介紹'
    guide = '<p><a class="guide-link" href="daytrail/index.html">查看安心足跡圖解指南</a></p>' if key == 'trail' else ''
    if key == 'dayi': guide = '<p><a class="guide-link" href="dayitalk/index.html">查看易說圖解指南</a></p>'
    status = f'<div class="status"><b>{badge}</b> v{v} · Build {build}</div>'
    cards += f'''<a class="card {key}" href="{target(key)}">{status}
<h3>{name}</h3><p>{summary}</p><span class="more">{action}</span></a>'''
    intro_text = f'<p>{summary}</p>'
    update_section = f'<section><h2>本版更新</h2>{rows(updates)}</section>'
    feature_section = f'<section><h2>主要功能</h2>{rows(features)}</section>'
    if key == 'trail':
        intro_text = '<p><strong>守護長輩，陪伴孩子，讓家人多一份安心。</strong></p><p>安心足跡是一款專為家庭照護與安全守護設計的 App。結合位置分享、日常足跡、生活提醒及一鍵報平安，讓家人即使不在身邊，也能多一份關心與安心。</p>'
        sections = feature_section + '\n' + update_section
    else:
        sections = update_section + '\n' + feature_section
    page(key,name,f'''<article>
<div class="intro {key}">{status}<h1>{name}</h1><p>{en} · {ios}</p>{intro_text}{guide}</div>
{sections}
<section><h2>使用須知</h2><p>{note}</p></section>
</article>''')
web_tools = [
    ('retirement', '臺灣退休金試算', '整合勞退舊制、勞退新制與勞保老年給付試算，比較一次領、月領及退休後的生活費規劃。',
     'https://hans52088.github.io/taiwan-retirement-calculator/', '立即開始試算 ↗'),
    ('led-studio', 'ESP32 光點工房', '專為 ESP32 與 64×32 HUB75 LED 看板設計，預覽顯示效果、設定門鈴訊息及定時公告，並匯出 Arduino 程式。',
     'https://hans52088.github.io/esp32-board-studio/', '開啟看板設定器 ↗')
]
tool_cards = ''.join(f'''<a class="card web-tool {theme}" href="{escape(url, quote=True)}">
<div class="status"><b>網頁工具</b> 免安裝</div><h3>{escape(name)}</h3><p>{escape(summary)}</p><span class="more">{escape(action)}</span></a>'''
    for theme, name, summary, url, action in web_tools)
page('index','App 與實用網頁工具',f'''<div class="hero"><h1>Project <span>99</span></h1><p>從日常生活出發，開發實用的 App 與網頁工具。</p></div>
<section id="ios-apps"><h2>iOS App</h2><p class="section-caption">原生 iPhone 應用程式</p><div class="cards">{cards}</div></section>
<section id="web-tools"><h2>實用網頁工具</h2><p class="section-caption">不需安裝，直接在手機或電腦的瀏覽器使用。</p><div class="cards">{tool_cards}</div></section>''')
