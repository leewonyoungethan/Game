#!/usr/bin/env python3
"""배포할 때 games.json 에 "repo" 가 적힌 게임 저장소의 최신 파일을 games/<dir>/ 로 가져온다.

- 게임이 다른 사이트로 넘어가지 않고 게임 센터(앱) 안에서 열리게 하기 위한 것.
- 저장소의 기본 브랜치를 그대로 가져온다 (각 게임 사이트가 배포하는 브랜치).
- 앱으로 열었을 때 돌아갈 수 있도록, 각 게임의 시작 HTML 에 작은 🏠 버튼 스크립트를 넣는다.

사용: python3 tools/fetch_games.py           (저장소 루트에서)
"""
import json, os, re, shutil, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SNIPPET = '\n<script src="../../app/back.js" defer></script>\n'

def tracked(path):
    out = subprocess.run(['git', 'ls-files', '--error-unmatch', path], cwd=ROOT, capture_output=True)
    return out.returncode == 0

def main():
    games = json.load(open(os.path.join(ROOT, 'games.json'), encoding='utf-8'))
    entries = {}
    for g in games:
        if not g.get('repo'):
            continue
        d = g.get('dir') or g['id']
        entries.setdefault((g['repo'], d), set()).add(g.get('entry') or 'index.html')
    failed = []
    for (repo, d), files in entries.items():
        dest = os.path.join(ROOT, 'games', d)
        if os.path.exists(dest) and tracked(os.path.join('games', d)):
            print(f'skip {d}: folder is part of this repository'); continue
        shutil.rmtree(dest, ignore_errors=True)
        r = subprocess.run(['git', 'clone', '--depth', '1', '--quiet', f'https://github.com/{repo}.git', dest],
                           env={**os.environ, 'GIT_LFS_SKIP_SMUDGE': '1', 'GIT_TERMINAL_PROMPT': '0'})
        if r.returncode != 0:
            failed.append(repo); continue
        shutil.rmtree(os.path.join(dest, '.git'), ignore_errors=True)
        for f in files:
            p = os.path.join(dest, f)
            if not os.path.exists(p):
                print(f'warning: {repo} has no {f}'); continue
            html = open(p, encoding='utf-8', errors='surrogateescape').read()
            if 'app/back.js' not in html:
                # lower() 로 찾으면 일부 글자(예: 터키어 İ)가 길이가 바뀌어 위치가 어긋나므로 정규식으로 찾는다
                ends = list(re.finditer(r'</body\s*>', html, re.I))
                i = ends[-1].start() if ends else -1
                html = html[:i] + SNIPPET + html[i:] if i >= 0 else html + SNIPPET
                open(p, 'w', encoding='utf-8', errors='surrogateescape').write(html)
        print(f'ok   {repo} -> games/{d}/ ({", ".join(sorted(files))})')
    if failed:
        # 가져오지 못한 게임은 games.json 의 url(원래 사이트)로 열리도록 표시해 둔다
        print('failed:', ', '.join(failed))
        path = os.path.join(ROOT, 'games.json')
        for g in games:
            if g.get('repo') in failed:
                g.pop('repo', None)
        json.dump(games, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)

if __name__ == '__main__':
    main()
