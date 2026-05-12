import os
import re

index_path = 'd:/Training/shrimp/python_web/templates/index.html'
with open(index_path, 'r', encoding='utf-8') as f:
    content = f.read()

categories_section = '''
<section class="py-14 md:py-24 bg-white dark:bg-slate-950 overflow-hidden">
<div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
<div class="text-center mb-14">
<span class="text-sky-600 font-bold uppercase tracking-[0.3em] text-sm mb-3 block" data-en="Our Core Categories" data-vi="Danh Mục Cốt Lõi">Our Core Categories</span>
<h2 class="text-4xl md:text-5xl font-display font-bold text-slate-900 dark:text-white mb-4" data-en="Premium Seafood Selection" data-vi="Lựa Chọn Hải Sản Cao Cấp">Premium Seafood Selection</h2>
<div class="w-20 h-1 bg-gradient-to-r from-sky-500 to-sky-700 mx-auto rounded-full"></div>
</div>
<div class="grid grid-cols-1 md:grid-cols-3 gap-8">
{% for category in categories %}
<div class="group rounded-3xl border border-slate-100 dark:border-slate-800 bg-slate-50 dark:bg-slate-900 hover:border-sky-300 hover:shadow-xl hover:shadow-sky-900/20 transition-all duration-500 overflow-hidden flex flex-col">
<div class="relative h-64 overflow-hidden bg-slate-200 dark:bg-slate-800">
<img src="{{ url_for('static', filename='images/' ~ category.image) }}" alt="{{ category.title }}" class="w-full h-full object-cover group-hover:scale-110 transition-transform duration-700">
<div class="absolute inset-0 bg-gradient-to-t from-slate-900/80 to-transparent"></div>
<h3 class="absolute bottom-6 left-6 text-2xl font-bold text-white tracking-wide">{{ category.title }}</h3>
</div>
<div class="p-8 flex-grow flex flex-col justify-between">
<p class="text-slate-500 dark:text-slate-400 text-sm leading-relaxed mb-6">{{ category.description }}</p>
<a href="{{ url_for('products') }}#{{ category.id }}" class="inline-flex items-center text-sky-600 dark:text-sky-400 font-bold hover:text-sky-800 dark:hover:text-sky-300 transition-colors text-sm uppercase tracking-wider group/link">
Explore <span class="material-symbols-outlined ml-2 group-hover/link:translate-x-1 transition-transform">arrow_forward</span>
</a>
</div>
</div>
{% endfor %}
</div>
</div>
</section>
'''

# Insert before 'Our Global Reach'
if 'Our Global Reach' in content and 'Our Core Categories' not in content:
    target = '<!-- ===== GLOBAL REACH'
    content = content.replace(target, categories_section + '\n' + target)
    with open(index_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print('Inserted Categories Section successfully')
else:
    print('Target not found or already inserted')
