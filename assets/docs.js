'use strict';

const $ = selector => document.querySelector(selector);
const $$ = selector => [...document.querySelectorAll(selector)];
const COPIED_LABELS = {
  en: 'Copied',
  ko: '복사됨',
  ja: 'コピー済み',
  'zh-Hans': '已复制',
  fr: 'Copié',
  de: 'Kopiert',
};
const copiedFallback = COPIED_LABELS[document.documentElement.lang] || COPIED_LABELS.en;
const decodeHash = raw => {
  try { return decodeURIComponent(raw); } catch { return raw; }
};

// Mobile menu and language menu toggles (matches site.js).
const languages = $('.language');
const menu = $('.hamburger');
if (menu) {
  const toggleMenu = open => {
    menu.setAttribute('aria-expanded', String(open));
    $('.topbar').classList.toggle('menu-open', open);
  };
  menu.addEventListener('click', () => toggleMenu(menu.getAttribute('aria-expanded') !== 'true'));
  document.addEventListener('click', e => {
    if (!menu.contains(e.target)) toggleMenu(false);
    if (languages && !languages.contains(e.target)) languages.open = false;
  });
  document.addEventListener('focusin', e => {
    if (languages && !languages.contains(e.target)) languages.open = false;
  });
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && languages?.open) {
      languages.open = false;
      languages.querySelector('summary')?.focus();
    }
    if (e.key === 'Escape' && menu.getAttribute('aria-expanded') === 'true') {
      toggleMenu(false);
      menu.focus();
    }
  });
}

// Screenshot lightbox.
const modal = $('dialog');
if (modal) {
  $$('.doc-shot').forEach(btn => {
    btn.addEventListener('click', () => {
      const img = btn.querySelector('img');
      if (!img) return;
      const copy = img.cloneNode();
      copy.loading = 'eager';
      modal.querySelector('div').replaceChildren(copy);
      modal.showModal();
    });
  });
  modal.addEventListener('click', e => {
    if (e.target === modal) modal.close();
  });
}

// Copy buttons for code blocks.
$$('.copy-code').forEach(btn => {
  const label = btn.textContent;
  let timer;
  btn.addEventListener('click', async () => {
    const code = btn.closest('.code-block')?.querySelector('pre code')?.textContent;
    if (!code) return;
    try {
      await navigator.clipboard.writeText(code);
      btn.textContent = btn.dataset.done || copiedFallback;
      btn.dataset.copied = 'true';
      clearTimeout(timer);
      timer = setTimeout(() => {
        btn.textContent = label;
        delete btn.dataset.copied;
      }, 1800);
    } catch {
      // Clipboard API unavailable in restricted contexts.
    }
  });
});

// Close mobile TOC after choosing a heading.
const mobileToc = $('.doc-toc-mobile details');
if (mobileToc) {
  mobileToc.querySelectorAll('a').forEach(link => {
    link.addEventListener('click', () => { mobileToc.open = false; });
  });
}

// Highlight the current section in the desktop TOC.
const tocLinks = $$('.side-toc a[href^="#"]');
if (tocLinks.length && 'IntersectionObserver' in window) {
  const byId = new Map(tocLinks.map(a => [decodeHash(a.getAttribute('href').slice(1)), a]));
  const headings = [...byId.keys()].map(id => document.getElementById(id)).filter(Boolean);
  let active = tocLinks[0];
  const setCurrent = link => {
    if (!link || link === active) return;
    active?.classList.remove('is-current');
    link.classList.add('is-current');
    active = link;
  };
  active.classList.add('is-current');
  const observer = new IntersectionObserver(entries => {
    const visible = entries.filter(e => e.isIntersecting).sort((a, b) => a.boundingClientRect.top - b.boundingClientRect.top);
    if (visible.length) setCurrent(byId.get(visible[0].target.id));
  }, { rootMargin: '-24px 0px -72% 0px', threshold: 0 });
  headings.forEach(h => observer.observe(h));
}

// Track DMG, checksum, and sample deck downloads in GA4.
document.addEventListener('click', e => {
  if (typeof window.gtag !== 'function') return;
  const link = e.target instanceof Element ? e.target.closest('a[href]') : null;
  if (!link) return;
  let url;
  try { url = new URL(link.href, location.href); } catch { return; }
  const file = decodeHash(url.pathname.split('/').pop() || '');
  const match = /\.(dmg|sha256|ophtml)$/i.exec(file);
  const ext = match ? match[1].toLowerCase() : (link.hasAttribute('download') ? (file.split('.').pop() || '').toLowerCase() : '');
  if (!ext) return;
  const info = {
    file_extension: ext,
    file_name: link.getAttribute('download') || file,
    link_text: link.textContent.trim().replace(/\s+/g, ' '),
    link_url: url.href,
  };
  window.gtag('event', 'file_download', info);
  if (ext === 'dmg') window.gtag('event', 'download_dmg', info);
});
