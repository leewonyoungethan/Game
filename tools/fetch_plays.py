#!/usr/bin/env python3
"""배포할 때 게임별 누적 플레이 시간(분)을 카운터 서버에서 모아 plays.json 으로 저장한다.

- 브라우저가 카운터 서버에 직접 묻지 못해도(막힘·요청 제한) 게임 센터에 숫자가 보이게 하기 위한 것.
- 하나라도 못 받아 오면 그 게임은 빼고 저장한다 (게임 센터가 마지막으로 본 숫자를 대신 쓴다).

사용: python3 tools/fetch_plays.py           (저장소 루트에서)
"""
import json, os, time, urllib.error, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COUNTER = 'https://abacus.jasoncameron.dev'
NS = 'leewonyoungethan-appdevclub'

def get(id_):
    url = f"{COUNTER}/get/{NS}/{urllib.parse.quote(id_, safe='')}-min"
    for attempt in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'appdev-games-build'}), timeout=15) as r:
                return int(json.load(r).get('value') or 0)
        except urllib.error.HTTPError as e:
            if e.code in (400, 404):
                return 0                     # 아직 아무도 안 한 게임
        except Exception:
            pass
        time.sleep(1 + attempt)
    return None

def main():
    games = json.load(open(os.path.join(ROOT, 'games.json'), encoding='utf-8'))
    plays = {}
    for g in games:
        v = get(g['id'])
        if v is not None:
            plays[g['id']] = v
        time.sleep(0.3)
    out = {'updated': int(time.time() * 1000), 'plays': plays}
    json.dump(out, open(os.path.join(ROOT, 'plays.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    print(f"plays.json: {len(plays)}/{len(games)} games, total {sum(plays.values())} min")

if __name__ == '__main__':
    main()
