// Mobile navigation
const toggle = document.querySelector('.nav-toggle');
const menu = document.getElementById('nav-menu');
toggle.addEventListener('click', () => {
  const open = menu.classList.toggle('open');
  toggle.setAttribute('aria-expanded', String(open));
});
menu.querySelectorAll('a').forEach((a) =>
  a.addEventListener('click', () => {
    menu.classList.remove('open');
    toggle.setAttribute('aria-expanded', 'false');
  })
);

// Footer year
document.getElementById('year').textContent = new Date().getFullYear();

// Contact form: opens the visitor's mail client (static site, no backend).
// To use a form service instead (e.g. Formspree), set the form's action/method and remove this handler.
const form = document.getElementById('contact-form');
if (form) form.addEventListener('submit', (e) => {
  e.preventDefault();
  const f = new FormData(e.target);
  const subject = `Project inquiry: ${f.get('platform')} — ${f.get('company') || f.get('name')}`;
  const body = [
    `Name: ${f.get('name')}`,
    `Company: ${f.get('company')}`,
    `Email: ${f.get('email')}`,
    `Platform: ${f.get('platform')}`,
    `Deployment: ${f.get('deployment')}`,
    '',
    f.get('message'),
  ].join('\n');
  window.location.href =
    `mailto:info@re-proc.com?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
});
