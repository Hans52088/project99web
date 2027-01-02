from pathlib import Path
import json, re
from html import escape
from hashlib import sha256
stylesheet_version=sha256(Path("dist/style.css").read_bytes()).hexdigest()[:12]
releases=json.loads(Path("releases.json").read_text())

apps = [
    ('dayi', '易說輸入法', 'Dayi Talk', '0.8.12', 64, '用智慧大易或智慧注音連打整句，也能用語音輸入。', 'iOS 16 以上',
     [('放大預覽佈局', '長按內建或自訂佈局縮圖即可查看鍵位，關閉後保留原佈局。'), ('換機備份', '可勾選 Cloudflare 帳號 ID 與 API Token，以明文寫入配置檔。請勿分享檔案。'), ('離線聯想', '加入台灣常用詞，保留個人學習紀錄與自編接續詞。')],
     [('離線打字', '在 iPhone「設定」的「一般」中選擇「鍵盤」，再到鍵盤清單新增易說。輸入時用地球鍵切換到易說，就能使用大易四碼、智慧大易、智慧注音、倉頡、簡易或 Dayi English。智慧輸入時可用浮動列標點分段，再按空白一次送出。智慧大易與智慧注音都能點句中的字局部修正。智慧注音可省略或混用聲調。'),
      ('打字小夥伴', '從鍵盤外觀選擇八位小夥伴，調整工具列左右位置、按鍵特效及動畫速度。'),
      ('智慧英文', 'Dayi English 支援自動空格、縮寫修正與選用的免空格連打。在個別輸入法設定開啟後即可試用。'),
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
     '請在本人知情同意下使用位置共享，並尊重長輩及孩童的隱私。定位權限、背景執行、裝置電量和網路狀況都可能影響更新速度與通知，提醒可能延遲或中斷。安心足跡是家庭照護輔助工具，無法保證防止走失，也無法取代緊急救援。'),
    ('homeupkeep', '家務保養管家', 'HomeUpkeep', '0.2.0', 3, '管理居家設備、家電與車輛的定期保養，記錄保固、提醒及維修費用。', 'iOS 17 以上', [('開發測試版', '目前為實機測試候選版本，已加入設備管理、保養範本、保固提醒與歷史紀錄。正式上架日期尚未確定。')], [('設備與保養計畫', '為家電、居家設備、車輛與濾芯建立資料，自訂保養週期、房間與分類，並由範本快速建立計畫。'), ('到期與保固提醒', '整理逾期、今日到期及近期保養項目，並設定保養及保固到期通知。提醒需允許系統通知。'), ('歷史與費用', '記錄完成日期、維修費用、備註及歷史，掌握家中設備的保養情況。'), ('離線與備份', '支援本機資料管理、JSON 備份及還原，無需登入。還原前請確認備份檔案內容。')], '功能仍在開發驗證中，尚未正式上架。保養週期僅供管理參考，請遵循設備原廠及專業保養指引。'),
    ('photoslim', '照片壓縮大師', 'PhotoSlim', '0.3.0', 4, '在手機本機壓縮照片、調整圖片尺寸和批次容量，方便分享並保護隱私。', 'iOS 17 以上', [('開發測試版', '目前為 iPhone 測試候選版本，支援整批容量控制、重試超標照片及分組分享；實機效能仍待驗證。')], [('照片壓縮與尺寸', '依用途選擇壓縮設定或自訂圖片尺寸與目標容量，保留原始照片。'), ('批次容量管理', '一次處理多張照片，以整批容量目標分配輸出空間，顯示實際結果及未達標項目。'), ('比較與分享', '預覽壓縮前後差異，依需求篩選達標檔案、重新命名與分組分享。'), ('本機隱私設計', '照片在裝置上進行處理，預設移除來源個人中繼資料，提供有限的拍攝日期或相機資訊保留選項。')], '功能仍在開發驗證中，尚未正式上架。壓縮結果依原圖、輸出格式及設定而異，不保證達到指定容量；記憶體與效能仍需實機量測。'),
    ('smartprice', '智慧比價助手', 'SmartPrice', '0.2.0', 2, '比較商品單價、促銷與折價券，計算美國及台灣購物的實際入手價。', 'iOS 17 以上', [('開發測試版', '目前為美國／台灣雙市場測試候選版本，支援地區、語言、幣別、單位及促銷成本設定。正式上架日期尚未確定。')], [('規格與單價比較', '依包裝重量、容量或件數計算有效單價，支援美式、公制與台斤台兩等單位。'), ('優惠與折價券', '試算買一送一、多件折扣、組合優惠及可併用的折價券，須自行確認適用條件。'), ('美國與台灣購物模式', '依地區設定常見商家、貨幣、計量單位，試算手動輸入的稅金、運費、免運門檻及回饋。'), ('個人價格歷史', '保存歷史單價，協助比較上次和最低紀錄，觀察可能的縮水式通膨；支援本機備份。')], '功能仍在開發驗證中，尚未正式上架。價格及優惠條件由使用者輸入，不是即時商家報價，結帳金額及適用規則以實際商家為準。'),
    ('mosaicguard', '隱私馬賽克', 'MosaicGuard', '0.2.1', 3, '在 iPhone 本機為照片加上馬賽克、純色遮擋與可愛貼圖，輔助臉部、眼睛區域定位，完成後確認並分享編輯副本。', 'iOS 17 以上', [('開發測試版', '新版固定上方圖片、下方設定獨立捲動，新增 100–500% 預覽縮放及移動模式。另支援自動偵測遮罩樣式、透明背景貼圖與 5–100% 輸出尺寸、解析度及實際 JPEG 容量。Xcode 編譯、簽署、升級安裝及啟動已驗證；模擬器 16 項測試中 15 項通過、1 項因 Vision 環境限制跳過，無失敗。新版完整功能仍待實機驗證，尚未正式上架。')], [('多種遮罩樣式', '自由框選指定區域，提供方格馬賽克、水晶馬賽克、高斯模糊、純色遮擋，及愛心、小貓、星星、小熊、笑臉五款透明背景貼圖。圖案外圍仍可見原圖。'), ('本機人臉與眼睛建議', '使用裝置上的 Vision 偵測臉部或雙眼位置，先檢視建議框、選擇樣式再套用，可個別更改或批次套用樣式到本次偵測遮罩。不辨識身分，也不保證偵測所有人物。'), ('編輯與匯出', '固定照片預覽可放大至 500%、移動或恢復符合畫面，並可切換遮罩模式精細編輯；預覽縮放不會裁切照片。移動、縮放或刪除遮罩，支援復原及重做。調整 5–100% 輸出尺寸，即時查看像素解析度；匯出前確認實際編碼後的平面 JPEG 和檔案容量，再儲存至相簿或透過系統分享。原圖不被覆寫。'), ('本機與隱私', '照片由使用者選取後在手機處理，匯出不複製來源 EXIF、GPS 等資料。輸出最長邊 4096 px、最多 1,200 萬像素，較大圖片會縮小；百分比以安全載入尺寸為基準。')], '開發測試候選，實機驗證尚待完成。馬賽克、模糊及自動偵測都無法保證匿名；貼圖透明外圍可能露出細節；敏感區域建議使用純色矩形並檢查輸出。')
]

pages = [('index', '首頁'), ('apps', 'iOS App')] + [(a[0], a[1]) for a in apps if a[0] in ('trail','dayi')] + [('tools', '實用網頁工具')]

def target(key):
    if key == "apps": return "index.html#ios-apps"
    if key == "tools": return "index.html#web-tools"
    if key == "dayi": return "dayitalk/index.html"
    if key == "photoslim": return "photoslim/index.html"
    if key == "mosaicguard": return "mosaicguard/index.html"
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
    if key in ('dayi','trail'):
        folder="dayitalk" if key=="dayi" else "daytrail"
        guidepage=Path("dist",folder,"index.html")
        content=re.sub(r'<a data-release="[^"]+".*?</a>',"",guidepage.read_text())
        link=f'<a data-release="{key}" href="../{key}.html" style="display:block;text-align:center;padding:12px;background:#e4f6f6;color:#095264;font:600 15px system-ui">v{v} · Build {build}　查看更新內容</a>'
        guidepage.write_text(content.replace('</header>','</header>'+link,1))
    badge = '操作指南' if key in ('trail','dayi') else '開發中'
    action = '查看圖解指南' if key in ('trail','dayi','photoslim','mosaicguard') else '查看介紹'
    guide = '<p><a class="guide-link" href="daytrail/index.html">查看安心足跡圖解指南</a></p>' if key == 'trail' else ''
    if key == 'dayi': guide = '<p><a class="guide-link" href="dayitalk/index.html">查看易說圖解指南</a></p>'
    if key == 'photoslim': guide = '<p><a class="guide-link" href="photoslim/index.html">查看照片壓縮大師圖解指南</a></p><p><a class="back-link" href="index.html#ios-apps">返回所有 iOS App</a></p>'
    elif key == 'mosaicguard': guide = '<p><a class="guide-link" href="mosaicguard/index.html">查看隱私馬賽克圖解指南</a></p><p><a class="back-link" href="index.html#ios-apps">返回所有 iOS App</a></p>'
    elif key not in ('trail','dayi'): guide = '<p><a class="back-link" href="index.html#ios-apps">返回所有 iOS App</a></p>'
    status = f'<div class="status"><b>{badge}</b> v{v} · Build {build}</div>'
    cards += f'''<a class="card {key}" href="{target(key)}">{status}
<h3>{name}</h3><p>{summary}</p><span class="more">{action}</span></a>'''
    intro_text = f'<p>{summary}</p>'
    update_section = f'<section><h2>本版更新</h2>{rows(updates)}</section>'
    feature_section = f'<section><h2>主要功能</h2>{rows(features)}</section>'
    if key == 'trail':
        intro_text = '<p><strong>守護長輩，陪伴孩子，讓家人多一份安心。</strong></p><p>安心足跡是一款專為家庭照護與安全守護設計的 App。結合位置分享、日常足跡、生活提醒及一鍵報平安，讓家人即使不在身邊，也能多一份關心與安心。</p>'
        sections = feature_section + '\n' + update_section
    elif key in ('homeupkeep','photoslim','smartprice','mosaicguard'):
        sections = feature_section + '\n' + update_section.replace('本版更新','目前開發進度',1)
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
