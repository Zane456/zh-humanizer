#!/usr/bin/env python3
"""用腾讯朱雀测文本。用法 python3 zhuque.py 文件.txt [更多文件]；文本会发到腾讯云。"""
import json, os, re, sys, urllib.error, urllib.request

KEY = os.path.expanduser('~/.claude/secrets/zhuque.key')
URL = 'https://ai-gateway.edgeone.link/v1/providers/zhuque-text/classify'
NAME = {0: '人工', 1: 'AI', 2: '疑似AI'}


def plain(t):
    t = re.sub(r'^```\w*\n?', '', t, flags=re.M)
    t = re.sub(r'^#+ ', '', t, flags=re.M)
    return re.sub(r'\n{3,}', '\n\n', re.sub(r'`|\*\*', '', t)).strip()


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    key = os.environ.get('ZHUQUE_API_KEY', '').strip()
    if not key and os.path.exists(KEY):
        key = open(KEY).read().strip()
    if not key:
        sys.exit(f'没有密钥。在腾讯云 EdgeOne Makers 控制台 Models > API Key 建一个，存到 {KEY}，或设环境变量 ZHUQUE_API_KEY')
    for f in sys.argv[1:]:
        text = plain(open(f, encoding='utf-8').read())
        req = urllib.request.Request(URL, data=json.dumps({'text': text, 'is_merge': True}).encode(), headers={
            'Authorization': 'Bearer ' + key, 'Content-Type': 'application/json', 'User-Agent': 'curl/8'})
        try:
            d = json.load(urllib.request.urlopen(req, timeout=90))
        except urllib.error.HTTPError as e:
            sys.exit(f'朱雀返回 {e.code} {e.read().decode()[:300]}')
        r = {k: float(v) for k, v in d['labels_ratio'].items()}
        print(f"{f}\n人工 {r.get('0', 0):.0%}  疑似AI {r.get('2', 0):.0%}  AI {r.get('1', 0):.0%}  "
              f"分数 {d['softmax_confidence']:.2f}（越低越像人写）  {len(text)} 字  用量 {d['makers_models_usage']['total_tokens']} token")
        for i, s in enumerate(d['segment_labels'], 1):
            body = s['text'].strip().replace('\n', ' ')
            print(f"  第{i}段 {NAME.get(s['label'], s['label'])} {s['conf']:.2f}  {body[:24]}…{body[-16:]}")


if __name__ == '__main__':
    main()
