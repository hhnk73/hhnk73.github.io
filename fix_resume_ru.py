from pathlib import Path
import re
import sys

path = Path('index.html')
if not path.is_file():
    sys.exit('Run this script from the website folder (index.html not found).')
original = path.read_bytes()
html = original.decode('utf-8')
if re.search(r'(?m)^(<<<<<<< |=======\s*$|>>>>>>> )', html):
    sys.exit('Unresolved Git conflict. No files changed.')
match = re.search(r'<div\b[^>]*\bid=["\']russian["\'][^>]*>', html)
if not match:
    sys.exit('Russian section not found. No files changed.')
end = html.find('</main>', match.end())
if end < 0:
    sys.exit('Unexpected HTML structure. No files changed.')
ru = html[match.start():end]
if 'ru-resume' not in ru or '<h2>КУРСЫ</h2>' not in ru:
    sys.exit('Unexpected Russian section. No files changed.')
replacements = {
    '<h1>ALEXEY SHMELEV</h1>': '<h1>АЛЕКСЕЙ ШМЕЛЕВ</h1>',
    'TG: ': 'Telegram: ',
    'Email: ': 'Почта: ',
    '<div>NLP/LLM Engineer</div>': '<div>NLP/LLM-инженер</div>',
    'Middle NLP/LLM Engineer': 'Middle NLP/LLM-инженер',
    'Junior / Junior+ NLP Engineer': 'Junior / Junior+ NLP-инженер',
    'NLP/LLM-инженер с коммерческим опытом более 2,5 лет в информационном поиске, семантическом поиске, нейросетевом ранжировании, RAG-системах и оценке качества LLM.': 'NLP/LLM-инженер со специализацией в информационном и семантическом поиске, нейросетевом ранжировании, RAG-системах и оценке качества LLM.',
    'плотного поиска': 'векторного поиска',
    'нейросетевым ранжированием, оптимизацией контекста': 'нейросетевым реранкингом, оптимизацией контекста',
    'с целевыми показателями <strong>Faithfulness': 'с целевыми показателями <strong>Faithfulness',
    'с целевым <strong>охватом автоматизации 70%</strong> и <strong>селективной точностью 98%</strong>': 'с целевой <strong>долей автоматической категоризации 70%</strong> и <strong>точностью 98% на автоматически обработанных товарах</strong>',
    'с использованием hard negative mining': 'с использованием hard negative mining',
    'батчинга и смешанной точности': 'батчинга и вычислений со смешанной точностью',
    'ML-инженерия:': 'ML-инжиниринг:',
    'ML System Design Course — проектирование ML-систем': 'ML System Design Course',
    'Deep Learning School — семестр 2: NLP': 'Deep Learning School – Semester 2: NLP',
    'Deep Learning School — семестр 1: классическое ML и CV': 'Deep Learning School – Semester 1: Classical ML &amp; CV',
    'Karpov Courses — основы математики для Data Science': 'Karpov Courses – Mathematics for Data Science Fundamentals',
    'Karpov Courses — основы Python с нуля': 'Karpov Courses – Python Fundamentals from Scratch',
}
for before, after in replacements.items():
    ru = ru.replace(before, after)
heading = re.compile(r'<h2>(?:ОПЫТ(?:\s*[—–-]\s*МОДЕЛИРУЕМЫЕ ПРОЕКТЫ|\s+РАБОТЫ)?|ПРОЕКТНЫЙ ОПЫТ)</h2>\s*<div class="section-body">')
note = '<p>Моделируемые проекты; показатели — целевые.</p>'
if note not in ru:
    ru, n = heading.subn('<h2>ОПЫТ</h2><div class="section-body">' + note, ru, count=1)
    if n != 1:
        sys.exit('Experience heading not found. No files changed.')
updated = html[:match.start()] + ru + html[end:]
if updated == html:
    print('Already up to date.')
else:
    backup = Path('index.html.bak')
    if not backup.exists():
        backup.write_bytes(original)
    path.write_bytes(updated.encode('utf-8'))
    print('Russian section updated. Backup: index.html.bak')
