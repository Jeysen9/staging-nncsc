// Animate only when elements enter the reading area. Without JS all copy is visible.
export function enhanceMotion() {
  if (matchMedia('(prefers-reduced-motion: reduce)').matches || !('IntersectionObserver' in window)) return;
  const observer = new IntersectionObserver(entries => {
    for (const entry of entries) {
      if (entry.isIntersecting) entry.target.classList.add('enter');
      else if (entry.boundingClientRect.top > innerHeight) entry.target.classList.remove('enter');
    }
  }, {rootMargin: '0px 0px -5% 0px'});
  for (const heading of document.querySelectorAll('.spread h2, .spread h3, footer h2')) {
    if (heading.children.length || heading.closest('.edition')) continue;
    const words = heading.textContent.trim().split(/\s+/);
    const fragment = document.createDocumentFragment();
    words.forEach((word,index) => {
      const mask = document.createElement('span');
      const ink = document.createElement('span');
      mask.className = 'word';
      ink.textContent = word;
      mask.append(ink);
      if (index) fragment.append(' ');
      fragment.append(mask);
    });
    heading.replaceChildren(fragment);
    observer.observe(heading);
  }
  for (const el of document.querySelectorAll('.feature-photo, .photo-grid figure')) {
    el.dataset.wipe = '';
    observer.observe(el);
  }
  for (const el of document.querySelectorAll('.skill-copy p, .directory p, .spread>.wrap>p')) {
    el.dataset.copy = '';
    observer.observe(el);
  }
  document.querySelectorAll('.spread').forEach(el => observer.observe(el));
}
