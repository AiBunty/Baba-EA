from pathlib import Path
text = Path('baba.mql5').read_text(encoding='utf-8', errors='ignore').splitlines()
brace = paren = 0
bad = []
for i, line in enumerate(text, 1):
    brace += line.count('{') - line.count('}')
    paren += line.count('(') - line.count(')')
    if brace < 0 or paren < 0:
        bad.append((i, brace, paren))
print('FINAL brace', brace, 'paren', paren)
print('BAD', bad[:20])
