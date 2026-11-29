const nav = document.querySelector('[data-tabs]');
const tabs = [...nav.querySelectorAll('a')];
const panels = tabs.map(tab => document.getElementById(tab.hash.slice(1)));
nav.setAttribute('role','tablist');
function select(index, updateUrl = false, focus = false) {
  tabs.forEach((tab,i) => {
    const active = i === index;
    tab.setAttribute('role','tab');
    tab.setAttribute('aria-controls',panels[i].id);
    tab.setAttribute('aria-selected',String(active));
    tab.tabIndex = active ? 0 : -1;
    panels[i].setAttribute('role','tabpanel');
    panels[i].hidden = !active;
    panels[i].classList.toggle('turn',active);
  });
  if (updateUrl) history.replaceState(null,'',tabs[index].hash);
  if (focus) tabs[index].focus({preventScroll:true});
}
tabs.forEach((tab,i) => {
  tab.addEventListener('click',event => {
    if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    select(i,true);
  });
  tab.addEventListener('keydown',event => {
    const n = tabs.length;
    const next = {ArrowLeft:(i+n-1)%n,ArrowRight:(i+1)%n,Home:0,End:n-1}[event.key];
    if (next === undefined) return;
    event.preventDefault();
    select(next,true,true);
  });
});
function restore() {
  const index = tabs.findIndex(tab => tab.hash === location.hash);
  select(Math.max(0,index));
}
restore();
window.addEventListener('hashchange',restore);
