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

// News & Blog filter
const chips = document.querySelectorAll('.chip[data-filter]');
chips.forEach((chip) =>
  chip.addEventListener('click', () => {
    const f = chip.dataset.filter;
    chips.forEach((c) => c.setAttribute('aria-pressed', String(c === chip)));
    document.querySelectorAll('#posts .post').forEach((p) => {
      p.hidden = f !== 'all' && p.dataset.cat !== f;
    });
  })
);

// Services page: highlight the section in view
const svcLinks = document.querySelectorAll('.svc-nav a[href^="#"]');
if (svcLinks.length && 'IntersectionObserver' in window) {
  const byId = {};
  svcLinks.forEach((a) => (byId[a.getAttribute('href').slice(1)] = a));
  const svcObserver = new IntersectionObserver(
    (entries) =>
      entries.forEach((e) => {
        if (e.isIntersecting) {
          svcLinks.forEach((a) => a.classList.remove('on'));
          byId[e.target.id]?.classList.add('on');
        }
      }),
    { rootMargin: '-30% 0px -60% 0px' }
  );
  document.querySelectorAll('.svc').forEach((s) => svcObserver.observe(s));
}
