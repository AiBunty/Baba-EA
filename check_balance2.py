from pathlib import Path
text = Path('baba.mql5').read_text(encoding='utf-8', errors='ignore').splitlines()
brace = 0
for i, line in enumerate(text, 1):
    b = line.count('{') - line.count('}')
    if b or brace or (i > len(text)-10):
        print(f'{i:5} brace_before={brace:2} delta={b:+d} brace_after={brace+b:2} | {line}')
    brace += b
print('FINAL brace', brace)
