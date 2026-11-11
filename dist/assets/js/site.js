(function () {
  'use strict';
  const toggle = document.querySelector('.menu-toggle');
  const nav = document.getElementById('main-navigation');
  if (toggle && nav) {
    toggle.addEventListener('click', () => {
      const open = toggle.getAttribute('aria-expanded') !== 'true';
      toggle.setAttribute('aria-expanded', String(open));
      nav.classList.toggle('is-open', open);
      toggle.setAttribute('aria-label', open ? 'Close navigation' : 'Open navigation');
    });
  }
  document.querySelectorAll('.nav-dropdown').forEach(btn => {
    btn.addEventListener('click', ev => {
      ev.stopPropagation();
      const open = btn.getAttribute('aria-expanded') !== 'true';
      document.querySelectorAll('.nav-dropdown').forEach(item => item.setAttribute('aria-expanded', 'false'));
      btn.setAttribute('aria-expanded', String(open));
    });
  });
  document.addEventListener('click', ev => {
    if (!ev.target.closest('.nav-group')) document.querySelectorAll('.nav-dropdown').forEach(b => b.setAttribute('aria-expanded', 'false'));
  });
  document.addEventListener('keydown', ev => {
    if (ev.key === 'Escape') {
      document.querySelectorAll('.nav-dropdown').forEach(b => b.setAttribute('aria-expanded','false'));
      if (toggle && nav) { toggle.setAttribute('aria-expanded','false'); nav.classList.remove('is-open'); }
    }
  });
  document.querySelectorAll('img[data-fallback]').forEach(img => {
    img.addEventListener('error', () => { if (!img.dataset.fallbackApplied) { img.dataset.fallbackApplied = 'yes'; img.src = img.dataset.fallback; } });
  });
  document.querySelectorAll('[data-demo-form]').forEach(form => {
    form.addEventListener('submit', e => {
      e.preventDefault();
      const message = form.querySelector('.form-message');
      if (!form.reportValidity()) return;
      if (message) message.textContent = 'Staging demo only: your form was validated locally. No information was submitted or stored.';
    });
  });
  const otherFieldPairs = [
    ['career-title', 'career-other'], ['institution', 'institution-other']
  ];
  otherFieldPairs.forEach(([selectID,inputID])=>{
    const select=document.getElementById(selectID), input=document.getElementById(inputID);
    if(!select||!input)return;
    const label=input.closest('label');
    const onChange=()=>{const show=select.value==='Other';label.hidden=!show;input.disabled=!show;input.required=show;};
    select.addEventListener('change',onChange);onChange();
  });
  document.querySelectorAll('.timeline-selector').forEach(selector=>{
    const output=document.getElementById('timeline-detail');
    const content={
      '2015':'Cyber Security Awareness', '2016':'Thunderbolt', '2017':'Next Generation Cyber Security Shift Focus',
      '2018':'Brainstorming', '2019':'Collaboration towards Industry 4.0 Cyber Security Solutions',
      '2020':'Cybersecurity Automated: rethinking the Human Role',
      '2023':'Cybersecurity in the era of the AI revolution',
      '2024':'10 Years Cyber Vigilant: Securing Namibia Together',
      '2025':'0 Trust. O Compromise: AI Knows!'
    };
    selector.addEventListener('click',e=>{
      const btn=e.target.closest('button[data-year]'); if(!btn)return;
      selector.querySelectorAll('button').forEach(b=>b.classList.toggle('selected',b===btn));
      if(output)output.textContent=`${btn.dataset.year}: ${content[btn.dataset.year] || 'Annual cybersecurity competition'}`;
    });
  });
})();
