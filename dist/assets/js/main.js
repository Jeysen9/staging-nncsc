import {enhanceMotion} from './motion.js';
enhanceMotion();
const menu = document.querySelector('.menu');
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && menu.open) {
    menu.open = false;
    menu.querySelector('summary').focus();
  }
});
document.addEventListener('click', event => {
  if (!menu.contains(event.target) || event.target.closest('nav a')) menu.open = false;
});
for (const form of document.querySelectorAll('[data-demo-form]')) {
  form.addEventListener('submit', event => {
    event.preventDefault();
    form.querySelector('output').textContent = 'Preview complete. No information was sent or stored.';
  });
  for (const field of form.elements) field.disabled = false;
  for (const [name, dependent] of [['your-career','career-other'],['organisation-name','organisation-other']]) {
    const select = form.elements.namedItem(name);
    const other = form.elements.namedItem(dependent);
    if (!select || !other) continue;
    const sync = () => {
      const show = select.value.startsWith('Other');
      other.closest('label').hidden = !show;
      other.disabled = !show;
      other.required = show;
      if (!show) other.value = '';
    };
    select.addEventListener('change',sync);
    sync();
  }
}
