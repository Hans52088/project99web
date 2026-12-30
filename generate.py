from pathlib import Path

apps = [
    ('dayi', '易說輸入法', 'Dayi Talk', '0.7.12', 42, '大易打字、語音輸入，打造順手的 iPhone 鍵盤。', 'iOS 16 以上',
     [('內建鍵盤更好辨認', '兩組大易佈局改名為「大易-1」和「大易-2」。佈局清單增加上下間距，保留原本的縮圖大小。預覽時，看空白鍵就能確認套用的佈局。'),
      ('換用新版離線聯想資料庫', '採用 RIME 官方 data-1.0 聯想資料庫，同時保留你平常打字累積的學習紀錄和自編接續詞。')],
     [('離線打字', '在 iPhone「設定」的「一般」中選擇「鍵盤」，再到鍵盤清單新增易說。輸入時用地球鍵切換到易說，就能使用大易四碼、連續輸入、聯想字或 Dayi English。'),
      ('讓語音辨識記住慣用詞', '在「語音設定」裡開啟「語音字典與輸出」，把常聽錯的詞設成替換規則。例如將「一說」換成「易說」，送出前再確認文字。'),
      ('自訂工具列', '把計算機、日期時間、復原輸入或剪貼簿放到工具列。打字時可以直接算出金額，再點「插入」帶入結果。')],
     '打字和切換輸入方案可離線使用。讀取系統剪貼簿需要開啟「允許完整取用」。使用 Groq 的 AI 整理功能需先設定金鑰，點選整理時會將文字傳送至 Groq。'),
    ('trail', '安心足跡', 'DayTrail', '0.9.40', 76, '記錄每日足跡，與家人分享位置和到離提醒。', 'iOS 17 以上',
     [('更新後恢復原有的 iCloud 共享', '更新 App 後，安心足跡會重新確認先前的授權。若手機暫時無法讀取資料，或定位權限仍待確認，App 會保留共享設定。你已主動停止的共享仍會維持關閉。'),
      ('記住家人頁的選擇', '家人頁會記住上一次選擇的共享方式。從舊版升級後，若先前沒有儲存這項偏好，第一次仍需自行選擇。')],
     [('回看一天的行程', '開始記錄後，安心足跡會儲存定位點和電池電量。在「歷程」選擇日期，就能查看地圖上的路線，或按時間順序回放。'),
      ('和家人分享位置', '雙方同意後，透過私人邀請分享位置。若更新後暫時看不到家人，請先確認網路與 iCloud 帳號，再回到家人頁重新整理。已刪除或撤銷的邀請，需要分享者重新授權。'),
      ('設定抵達與離開提醒', '為住家等常去的地點設定範圍。家人進入或離開時，通知會顯示姓名、地點和事件發生時間。')],
     '請在本人知情同意下使用位置共享。定位權限、背景執行和網路狀況都可能影響更新速度，提醒也可能延遲。安心足跡無法保證防走失，也無法取代緊急救援。')
]

pages = [('index', '首頁')] + [(a[0], a[1]) for a in apps]

def page(key, title, body):
    nav = ''.join(f'<a href="{slug}.html"'+(' aria-current="page"' if slug == key else '')+f'>{label}</a>' for slug,label in pages)
    Path('dist', key+'.html').write_text(f'''<!doctype html>
<html lang="zh-Hant-TW">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}｜Project 99</title>
<link rel="icon" href="logo.svg">
<link rel="stylesheet" href="style.css">
</head>
<body><div class="wrap">
<header><a class="brand" href="index.html"><img src="logo.svg" alt="">Project 99</a><nav aria-label="主要選單">{nav}</nav></header>
<main>{body}</main>
<footer>© Project 99<a href="index.html">所有 App</a></footer>
</div></body></html>
''', encoding='utf-8')

def rows(items):
    return '\n'.join(f'<h3>{name}</h3><p>{content}</p>' for name,content in items)

cards = ''
for key,name,en,v,build,summary,ios,updates,features,note in apps:
    status = f'<div class="status"><b>開發中</b> v{v} · Build {build}</div>'
    cards += f'''<a class="card {key}" href="{key}.html">{status}
<h3>{name}</h3><p>{summary}</p><span class="more">查看介紹</span></a>'''
    page(key,name,f'''<article>
<div class="intro {key}">{status}<h1>{name}</h1><p>{en} · {ios}</p><p>{summary}</p></div>
<section><h2>本版更新</h2>{rows(updates)}</section>
<section><h2>主要功能</h2>{rows(features)}</section>
<section><h2>使用須知</h2><p>{note}</p></section>
</article>''')
page('index','開發中的 App',f'''<div class="hero"><h1>Project <span>99</span></h1><p>從日常出發，開發實用的 iOS App。</p></div>
<section><h2>開發中的 App</h2><div class="cards">{cards}</div></section>''')
