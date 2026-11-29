const dialog = document.querySelector('.viewer');
const photos = [...document.querySelectorAll('[data-photo]')];
if (typeof dialog.showModal === 'function' && photos.length) {
  let index = 0;
  function show(position) {
    index = (position + photos.length) % photos.length;
    const link = photos[index];
    const image = dialog.querySelector('img');
    image.src = link.href;
    image.alt = link.querySelector('img').alt;
    dialog.querySelector('p').textContent = image.alt;
  }
  photos.forEach((link,i) => link.addEventListener('click',event => {
    if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    show(i);
    dialog.showModal();
  }));
  for (const button of dialog.querySelectorAll('[data-step]')) {
    button.hidden = photos.length === 1;
    button.addEventListener('click',() => show(index + Number(button.dataset.step)));
  }
  dialog.querySelector('[data-close]').addEventListener('click',() => dialog.close());
  dialog.addEventListener('keydown',event => {
    if (event.key === 'ArrowLeft') show(index-1);
    if (event.key === 'ArrowRight') show(index+1);
  });
}
