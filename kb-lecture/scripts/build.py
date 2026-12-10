import glob, os, re, sys

d = os.path.dirname(os.path.abspath(__file__))
root = d
parts = sorted(glob.glob(os.path.join(root, '*.html')))
if not parts:
    sys.exit('no *.html parts in ' + root)
out = ''.join(open(p, encoding='utf-8').read() for p in parts)

tail = '''</main>
<link rel="stylesheet" href="https://fastly.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.css">
<script defer src="https://fastly.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.js"></script>
<script defer src="https://fastly.jsdelivr.net/npm/katex@0.16.9/dist/contrib/auto-render.min.js"
  onload="renderMathInElement(document.body,{delimiters:[{left:'\\\\[',right:'\\\\]',display:true},{left:'\\\\(',right:'\\\\)',display:false}],throwOnError:false})"></script>
</body>
</html>
'''
out += tail

def fix(t):
    return t.replace('\x0c', '\\f').replace('\x08', '\\b').replace('\r', '\\r')

out = re.sub(r'\\\((.+?)\\\)', lambda m: '\\(' + fix(m.group(1)) + '\\)', out, flags=re.S)
out = re.sub(r'\\\[(.+?)\\\]', lambda m: '\\[' + fix(m.group(1)) + '\\]', out, flags=re.S)

name = os.path.basename(root.rstrip('/')).replace('_parts', '')
dst = os.path.join(os.path.dirname(root), name + '.html')
open(dst, 'w', encoding='utf-8').write(out)

depth = 0
for m in re.finditer(r'<div\b|</div>', out):
    depth += 1 if m.group(0) == '<div' else -1
print('bytes', len(out), 'depth', depth, 'parts', [os.path.basename(p) for p in parts])
print('->', dst)
