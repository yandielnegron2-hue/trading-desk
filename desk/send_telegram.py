import os,glob,json,urllib.request,urllib.parse,urllib.error
t=open(sorted(glob.glob('state/report-*.txt'))[-1]).read()[:4000]
d=urllib.parse.urlencode({'chat_id':os.environ['TELEGRAM_CHAT_ID'],'text':t}).encode()
try:
    urllib.request.urlopen(f"https://api.telegram.org/bot{os.environ['TELEGRAM_BOT_TOKEN']}/sendMessage",d,timeout=30)
    print("telegram sent")
except urllib.error.HTTPError as e:
    try: desc=json.loads(e.read()).get('description','')
    except Exception: desc=''
    print(f"::warning::Telegram send failed (HTTP {e.code}): {desc}. The desk run itself finished; check the bot isn't blocked and TELEGRAM_CHAT_ID is right.")
except Exception as e:
    print(f"::warning::Telegram send failed: {e}")
