import os
text = open('blog.html', 'r', encoding='utf-8').read()
text = text.replace('\\1', '<span class="blog-category">')
open('blog.html', 'w', encoding='utf-8').write(text)
print("Fixed blog.html")
