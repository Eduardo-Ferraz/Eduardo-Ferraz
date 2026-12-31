"""Keeps the numbers of the profile README up to date. Runs four times a day (.github/workflows/update-profile.yml).

    python scripts/update_profile.py

It reads the public contribution calendar and the public pull requests, draws assets/activity-*.svg and rewrites the
blocks of README.md between <!-- name:start --> and <!-- name:end -->. The sentences about each pull request are in
data/open-source.json; whether it was accepted comes from GitHub. If GitHub answers something unexpected, it stops
with an error and nothing changes.
"""
import datetime
import html
import json
import os
import pathlib
import re
import sys
import urllib.parse
import urllib.request

USER = 'Eduardo-Ferraz'
FIRST_JOB = datetime.date(2022, 12, 1)
ROOT = pathlib.Path(__file__).resolve().parent.parent
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
THEMES = {
    'light': dict(ink='#1f2328', soft='#59636e', bar='#257de0', line='#d1d9e0', card='#ffffff'),
    'dark': dict(ink='#f0f6fc', soft='#9198a1', bar='#338ced', line='#3d444d', card='#0d1117'),
}


def read_calendar():
    request = urllib.request.Request(
        f'https://github.com/users/{USER}/contributions',
        headers={'X-Requested-With': 'XMLHttpRequest', 'User-Agent': 'profile-readme'},
    )
    page = urllib.request.urlopen(request, timeout=30).read().decode('utf-8')
    cells = re.findall(r'data-date="(\d{4}-\d\d-\d\d)"[^>]*?id="([^"]+)"', page)
    tips = dict(re.findall(r'<tool-tip[^>]*for="([^"]+)"[^>]*>([^<]*)<', page))
    days = {}
    for date, cell in cells:
        tip = re.match(r'\s*([\d,]+|No) contribution', tips.get(cell, ''))
        if not tip:
            sys.exit(f'no count for {date}: the calendar page changed')
        days[datetime.date.fromisoformat(date)] = 0 if tip[1] == 'No' else int(tip[1].replace(',', ''))
    total = re.search(r'([\d,]+)\s+contributions\s+in the last year', page)
    if len(days) < 360 or not total:
        sys.exit(f'only {len(days)} days read: the calendar page changed')
    total = int(total[1].replace(',', ''))
    if abs(sum(days.values()) - total) > total * 0.02:
        sys.exit(f'the days add up to {sum(days.values())}, the page says {total}')
    return days, total


def read_pull_requests(not_counted):
    """Public pull requests in other people's projects: {'owner/repo#1': (state, title, url)}."""
    query = f'author:{USER} type:pr is:public ' + ' '.join(f'-user:{owner}' for owner in not_counted)
    found, page = {}, 1
    while True:
        url = 'https://api.github.com/search/issues?' + urllib.parse.urlencode({'q': query, 'per_page': 100, 'page': page})
        headers = {'Accept': 'application/vnd.github+json', 'User-Agent': 'profile-readme'}
        if os.environ.get('GITHUB_TOKEN'):
            headers['Authorization'] = f"Bearer {os.environ['GITHUB_TOKEN']}"
        answer = json.load(urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30))
        if answer.get('incomplete_results'):
            sys.exit('GitHub returned an incomplete search')
        for item in answer['items']:
            key = '/'.join(item['repository_url'].split('/')[-2:]) + f"#{item['number']}"
            state = 'accepted' if item['pull_request'].get('merged_at') else 'review' if item['state'] == 'open' else 'closed'
            found[key] = (state, item['title'], item['html_url'])
        if len(found) >= answer['total_count'] or not answer['items']:
            return found
        page += 1


def cards(highlights, pulls):
    """The four cards, two per row. A pull request that was turned down leaves the page by itself."""
    cells = []
    for item in highlights:
        state, _, url = pulls.get(item['pr'], ('closed', '', ''))
        if 'card' in item and state != 'closed':
            label = 'accepted' if state == 'accepted' else 'under review'
            cells.append(f'<td width="50%" valign="top"><b>{item["card"]}</b><br>{html.escape(item["short"], quote=False)}<br>'
                         f'<sub><a href="{url}">{item["pr"].split("/")[1]}</a> · {label}</sub></td>')
    rows = [''.join(cells[i:i + 2]) for i in range(0, len(cells), 2)]
    return '<table>\n' + '\n'.join(f'<tr>{row}</tr>' for row in rows) + '\n</table>'


def full_list(highlights, pulls):
    texts, lines = {item['pr']: item['long'] for item in highlights}, []
    for state, title in (('accepted', 'Accepted'), ('review', 'Under review')):
        keys = [k for k in texts if pulls.get(k, ('',))[0] == state]
        keys += sorted(k for k in pulls if pulls[k][0] == state and k not in texts)
        lines += ['', f'**{title} ({len(keys)})**', '']
        lines += [f'- {texts.get(k) or pulls[k][1].rstrip(".") + "."} [{k}]({pulls[k][2]})' for k in keys]
    return '\n'.join(lines).strip()


def replace_block(readme, name, content):
    pattern = re.compile(rf'(<!-- {name}:start -->).*?(<!-- {name}:end -->)', re.S)
    if len(pattern.findall(readme)) != 1:
        sys.exit(f'README.md needs exactly one block "{name}"')
    return pattern.sub(lambda m: f'{m[1]}{content}{m[2]}', readme)


def by_month(days):
    """The last 12 calendar months, the current one included."""
    months = {}
    for day, count in days.items():
        months[(day.year, day.month)] = months.get((day.year, day.month), 0) + count
    return sorted(months.items())[-12:]


def text(x, y, content, size, color, weight=400, anchor='start'):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{weight}" fill="{color}" '
            f'text-anchor="{anchor}">{content}</text>')


def draw(days, total, accepted, review, theme, narrow):
    c = THEMES[theme]
    width, height = (360, 356) if narrow else (780, 300)
    months, last = by_month(days), max(days)
    active = sum(count > 0 for count in days.values())
    best_key, best = max(months, key=lambda item: item[1])
    best_name = datetime.date(*best_key, 1).strftime('%B')
    tiles = [(f'{total:,}', 'contributions'), (str(active), 'active days'), (str(accepted), 'accepted' if narrow else 'accepted in open source')]
    if not narrow:
        tiles.append((str(review), 'under review'))
    pad = 20 if narrow else 28
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" '
           f'role="img" aria-label="{total:,} contributions in the last 12 months, on {active} days. Busiest month: {best_name}, {best:,}." '
           f'font-family="{FONT}">',
           f'<rect x=".5" y=".5" width="{width - 1}" height="{height - 1}" rx="10" fill="{c["card"]}" stroke="{c["line"]}"/>',
           text(pad, 34, 'My last 12 months on GitHub', 15 if narrow else 16, c['ink'], 600)]
    step = (width - 2 * pad) / 3 if narrow else 185
    for i, (value, label) in enumerate(tiles):
        out.append(text(pad + i * step, 78 if narrow else 84, value, 26 if narrow else 34, c['ink'], 700))
        out.append(text(pad + i * step, 98 if narrow else 107, label, 12 if narrow else 14, c['soft']))
    top, base = (142, height - 42) if narrow else (146, height - 40)
    slot = (width - 2 * pad) / 12
    thick = min(24, slot * 0.66)
    out.append(f'<line x1="{pad}" x2="{width - pad}" y1="{base}" y2="{base}" stroke="{c["line"]}"/>')
    for i, ((year, month), count) in enumerate(months):
        x, h = pad + i * slot + (slot - thick) / 2, (base - top) * count / best
        r = min(4, h)
        if h > 0:
            out.append(f'<path d="M{x:.1f} {base}v{-(h - r):.1f}q0 {-r:.1f} {r:.1f} {-r:.1f}h{thick - 2 * r:.1f}q{r:.1f} 0 {r:.1f} {r:.1f}v{h - r:.1f}z" fill="{c["bar"]}"/>')
        name = datetime.date(year, month, 1).strftime('%b')
        out.append(text(x + thick / 2, base + 18, name[0] if narrow else name, 12, c['soft'], anchor='middle'))
        if not narrow or count == best:
            out.append(text(x + thick / 2, base - h - 7, f'{count:,}', 12, c['ink'], 600 if count == best else 400, 'middle'))
    out.append(text(width - pad, height - 9 if narrow else 34, f'updated {last.day} {last:%b %Y}', 11 if narrow else 12, c['soft'], anchor='end'))
    return '\n'.join(out) + '\n</svg>\n'


def main():
    data = json.loads((ROOT / 'data' / 'open-source.json').read_text(encoding='utf-8'))
    days, total = read_calendar()
    pulls = read_pull_requests(data['not_counted'])
    states = [state for state, _, _ in pulls.values()]
    accepted, review = states.count('accepted'), states.count('review')
    if not accepted:
        sys.exit('no accepted pull request found: the search changed')
    drawings = {f'activity-{theme}{"-narrow" if narrow else ""}.svg': draw(days, total, accepted, review, theme, narrow)
                for theme in THEMES for narrow in (False, True)}
    active, last = sum(count > 0 for count in days.values()), max(days)
    months = ', '.join(f'{datetime.date(y, m, 1):%b %Y} {count:,}' for (y, m), count in by_month(days))
    alt = f'{total:,} contributions in the last 12 months, on {active} days. {accepted} open-source contributions accepted, {review} under review.'
    picture = '\n'.join([
        '', '<picture>',
        '  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/activity-dark-narrow.svg">',
        '  <source media="(max-width: 600px)" srcset="assets/activity-light-narrow.svg">',
        '  <source media="(prefers-color-scheme: dark)" srcset="assets/activity-dark.svg">',
        f'  <img alt="{alt}" src="assets/activity-light.svg" width="100%">', '</picture>', ''])
    path = ROOT / 'README.md'
    readme = path.read_text(encoding='utf-8')
    readme = replace_block(readme, 'activity', picture)
    years = f'{(last - FIRST_JOB).days // 365.25:.0f} years'
    readme = replace_block(readme, 'years', years)
    readme = replace_block(readme, 'years-text', years)
    readme = replace_block(readme, 'count', f'**{accepted} accepted, {review} under review.**')
    readme = replace_block(readme, 'cards', '\n' + cards(data['highlights'], pulls) + '\n')
    readme = replace_block(readme, 'activity-text', f'{alt} By month: {months}. Updated {last:%Y-%m-%d}.')
    readme = replace_block(readme, 'list', '\n' + full_list(data['highlights'], pulls) + '\n')
    (ROOT / 'assets').mkdir(exist_ok=True)
    for name, drawing in drawings.items():
        (ROOT / 'assets' / name).write_text(drawing, encoding='utf-8', newline='\n')
    path.write_text(readme, encoding='utf-8', newline='\n')
    print(alt)


if __name__ == '__main__':
    main()
