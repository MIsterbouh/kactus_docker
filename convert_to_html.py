import re
import sys

def parse_markdown_table(lines):
    html = '<table border="1" style="border-collapse: collapse; width: 100%;">\n'
    headers = [h.strip() for h in lines[0].strip('|').split('|')]
    html += '  <tr>\n'
    for h in headers:
        html += f'    <th style="padding: 8px; background-color: #f2f2f2;">{h}</th>\n'
    html += '  </tr>\n'
    
    for line in lines[2:]: # Skip separator line
        cells = [c.strip() for c in line.strip('|').split('|')]
        html += '  <tr>\n'
        for c in cells:
            html += f'    <td style="padding: 8px;">{c}</td>\n'
        html += '  </tr>\n'
    html += '</table>\n'
    return html

def markdown_to_html(md_content):
    html = """<html>
<head>
<meta charset="utf-8">
<style>
body { font-family: Arial, sans-serif; line-height: 1.6; }
h1, h2, h3 { color: #2e74b5; }
table { border-collapse: collapse; width: 100%; margin-bottom: 20px; }
th, td { border: 1px solid #ddd; padding: 8px; text-align: left; }
th { background-color: #f2f2f2; }
code { background-color: #f9f9f9; padding: 2px 4px; border-radius: 4px; font-family: monospace; }
pre { background-color: #f9f9f9; padding: 10px; border-radius: 4px; overflow-x: auto; }
</style>
</head>
<body>
"""
    lines = md_content.split('\n')
    in_table = False
    table_buffer = []
    
    i = 0
    while i < len(lines):
        line = lines[i].rstrip()
        
        # Tables
        if line.strip().startswith('|'):
            in_table = True
            table_buffer.append(line)
            i += 1
            continue
        elif in_table:
            html += parse_markdown_table(table_buffer)
            in_table = False
            table_buffer = []
        
        # Headers
        if line.startswith('# '):
            html += f'<h1>{line[2:]}</h1>\n'
        elif line.startswith('## '):
            html += f'<h2>{line[3:]}</h2>\n'
        elif line.startswith('### '):
            html += f'<h3>{line[4:]}</h3>\n'
        
        # Lists
        elif line.strip().startswith('- '):
            content = line.strip()[2:]
            # basic bold formatting
            content = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', content)
            content = re.sub(r'`(.*?)`', r'<code>\1</code>', content)
            html += f'<ul><li>{content}</li></ul>\n' # formatting shortcut: each item is its own list, visually simpler to code quickly
        
        # Paragraphs / Empty lines
        elif line.strip() == '':
            html += '<br>\n'
        else:
            content = line
            content = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', content)
            content = re.sub(r'`(.*?)`', r'<code>\1</code>', content)
            html += f'<p>{content}</p>\n'
            
        i += 1
        
    if in_table:
        html += parse_markdown_table(table_buffer)

    html += "</body></html>"
    return html

try:
    with open('technical_documentation.md', 'r', encoding='utf-8') as f:
        md = f.read()
    
    html = markdown_to_html(md)
    
    with open('Documentation_Technique.html', 'w', encoding='utf-8') as f:
        f.write(html)
        
    print("Conversion successful: Documentation_Technique.html")
except Exception as e:
    print(f"Error: {e}")
