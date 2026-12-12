from pathlib import Path
import html
q = Path('index.qmd')
before, rest = q.read_text().split('srcdoc="',1)
after = rest.split('"',1)[1]
deck = html.escape(Path('brief.html').read_text()).replace('\n','&#10;')
q.write_text(before+'srcdoc="'+deck+'"'+after)
