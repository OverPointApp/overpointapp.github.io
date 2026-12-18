'use strict';

const $ = selector => document.querySelector(selector);
const $$ = selector => [...document.querySelectorAll(selector)];
const track = (name, params) => {
  if (typeof window.gtag === 'function') window.gtag('event', name, params);
};
const languages = $('.language');

document.addEventListener('click', e => {
  const link = e.target instanceof Element ? e.target.closest('a[href]') : null;
  if (!link) return;
  let url;
  try { url = new URL(link.href, location.href); } catch { return; }
  let file = url.pathname.split('/').pop() || '';
  try { file = decodeURIComponent(file); } catch {}
  const match = /\.(dmg|sha256|ophtml)$/i.exec(file);
  const ext = match ? match[1].toLowerCase() : (link.hasAttribute('download') ? (file.split('.').pop() || '').toLowerCase() : '');
  if (!ext) return;
  const info = {
    file_extension: ext,
    file_name: link.getAttribute('download') || file,
    link_text: link.textContent.trim().replace(/\s+/g, ' '),
    link_url: url.href,
  };
  track('file_download', info);
  if (ext === 'dmg') track('download_dmg', info);
});

// Navigation and the gallery work independently of the live preview.
const menu = $('.hamburger');
function toggleMenu(open) {
  menu.setAttribute('aria-expanded', String(open));
  $('.topbar').classList.toggle('menu-open', open);
}
menu.addEventListener('click', () => toggleMenu(menu.getAttribute('aria-expanded') !== 'true'));
document.addEventListener('click', e => {
  if (!menu.contains(e.target)) toggleMenu(false);
  if (!languages.contains(e.target)) languages.open = false;
});
document.addEventListener('focusin', e => {
  if (!languages.contains(e.target)) languages.open = false;
});
document.addEventListener('keydown', e => {
  if (e.key === 'Escape' && languages.open) {
    languages.open = false;
    languages.querySelector('summary').focus();
  }
  if (e.key === 'Escape' && menu.getAttribute('aria-expanded') === 'true') {
    toggleMenu(false);
    menu.focus();
  }
});

const shots = $$('.screenshots img');
const choices = $$('.choices details');
choices.forEach((item, i) => {
  item.querySelector('summary').addEventListener('click', e => {
    e.preventDefault();
    choices.forEach((section, j) => {
      section.open = i === j;
      shots[j].hidden = i !== j;
    });
  });
  item.addEventListener('toggle', () => {
    if (item.open) shots.forEach((shot, j) => { shot.hidden = i !== j; });
  });
});
const modal = $('dialog');
$('.screenshots button').addEventListener('click', () => {
  const image = shots.find(shot => !shot.hidden).cloneNode();
  image.loading = 'eager';
  modal.querySelector('div').replaceChildren(image);
  modal.showModal();
});
modal.addEventListener('click', e => {
  if (e.target === modal) modal.close();
});

const current = $('#current');
const demo = $('#demo');
const surface = $('.console');
const tryDemo = $('#try');
const hint = $('.hint');
const defaultHint = hint.textContent;
const example = $('.open').href;
const film = $('.film');
let stopTools = null;

for (const btn of $$('.forward, .laser, .pen')) btn.disabled = true;

// Where there is a film, it takes the demo's place until the visitor asks for the demo,
// and the hero button toggles between the live deck and playing the film.
if (film) {
  const video = film.querySelector('video');
  const play = film.querySelector('button');
  const label = tryDemo.querySelector('span');
  const defaultLabel = label.textContent;
  const altLabel = tryDemo.dataset.altLabel || defaultLabel;
  let showingDemo = false;

  function setDemoVisible(show, { autoplay = false } = {}) {
    showingDemo = show;
    if (show) video.pause();
    film.hidden = show;
    demo.hidden = !show;
    label.textContent = show ? altLabel : defaultLabel;
    tryDemo.href = show ? '#film' : '#demo';
    if (show) {
      current.loading = 'eager';
      current.contentDocument?.documentElement.removeAttribute('data-paused');
      surface.focus({ preventScroll: true });
    } else {
      stopTools?.();
      current.contentDocument?.documentElement.setAttribute('data-paused', '');
      if (autoplay) video.play().catch(() => {});
    }
  }

  tryDemo.addEventListener('click', e => {
    e.preventDefault();
    if (showingDemo) {
      setDemoVisible(false, { autoplay: true });
      history.replaceState(null, '', '#film');
    } else {
      track('try_demo', { link_text: defaultLabel });
      setDemoVisible(true);
      history.replaceState(null, '', '#demo');
    }
  });

  if (location.hash === '#demo') setDemoVisible(true);

  // The cover shows one large play button. The browser's own controls take over from there.
  video.controls = false;
  play.hidden = false;
  play.addEventListener('click', () => video.play());
  video.addEventListener('play', () => {
    video.controls = true;
    if (document.activeElement === play) video.focus();
    play.hidden = true;
  }, { once: true });
}

// Coordinates are normalized so marks keep their position across window sizes.
function setupInk(surface) {
  const canvas = $('.drawing');
  let tool = null;
  let paths = [];
  let pointer = null;
  let stroke = null;
  const pen = $('.pen');
  const laser = $('.laser');
  const clear = $('.clear');

  function paint() {
    const ctx = canvas.getContext('2d');
    const { width, height } = canvas;
    ctx.clearRect(0, 0, width, height);
    ctx.strokeStyle = '#ff9946';
    ctx.lineWidth = width * .0055;
    ctx.lineCap = ctx.lineJoin = 'round';
    for (const points of paths) {
      ctx.beginPath();
      ctx.moveTo(points[0][0] * width, points[0][1] * height);
      for (const [x, y] of points) ctx.lineTo(x * width, y * height);
      ctx.stroke();
    }
    if (pointer) {
      const [x, y] = pointer;
      const r = width * .0085;
      ctx.save();
      ctx.shadowColor = '#ff1800';
      ctx.shadowBlur = r * 2.2;
      ctx.fillStyle = '#ff411e';
      ctx.strokeStyle = '#ffe3ce';
      ctx.lineWidth = r * .28;
      ctx.beginPath();
      ctx.arc(x * width, y * height, r, 0, 2 * Math.PI);
      ctx.fill();
      ctx.stroke();
      ctx.restore();
    }
    clear.hidden = paths.length === 0;
  }

  function select(next) {
    tool = next;
    pointer = stroke = null;
    pen.setAttribute('aria-pressed', String(tool === pen));
    laser.setAttribute('aria-pressed', String(tool === laser));
    surface.classList.toggle('marking', Boolean(tool));
    surface.classList.toggle('lasering', tool === laser);
    paint();
  }

  function position(e) {
    const rect = canvas.getBoundingClientRect();
    return [(e.clientX - rect.left) / rect.width, (e.clientY - rect.top) / rect.height];
  }

  const resize = new ResizeObserver(() => {
    const rect = canvas.getBoundingClientRect();
    canvas.width = Math.round(rect.width * Math.min(devicePixelRatio, 2));
    canvas.height = Math.round(rect.height * Math.min(devicePixelRatio, 2));
    paint();
  });
  resize.observe(canvas.parentElement);

  for (const btn of [pen, laser]) {
    btn.addEventListener('click', () => select(tool === btn ? null : btn));
  }
  clear.addEventListener('click', () => { paths = []; select(null); });
  canvas.addEventListener('pointerdown', e => {
    if (!e.isPrimary || e.button !== 0) return;
    canvas.setPointerCapture(e.pointerId);
    if (tool === pen) {
      stroke = [position(e)];
      paths.push(stroke);
    } else if (tool === laser) {
      pointer = position(e);
    }
    paint();
  });
  canvas.addEventListener('pointermove', e => {
    if (!e.isPrimary) return;
    if (tool === laser) pointer = position(e);
    else if (stroke) stroke.push(position(e));
    else return;
    paint();
  });
  canvas.addEventListener('pointerup', e => {
    if (!e.isPrimary) return;
    stroke = null;
    if (e.pointerType !== 'mouse') pointer = null;
    paint();
  });
  for (const type of ['pointerleave', 'pointercancel']) {
    canvas.addEventListener(type, e => {
      if (!e.isPrimary) return;
      stroke = pointer = null;
      paint();
    });
  }

  return {
    paint,
    togglePen: () => select(tool === pen ? null : pen),
    toggleLaser: () => select(tool === laser ? null : laser),
    stop: () => select(null),
    reset() { paths = []; select(null); },
  };
}

function setupSlideshow() {
  const deck = current.contentDocument;
  const presenter = current.contentWindow.OverPointDeck;
  const slides = [...deck.querySelectorAll('.slide')];
  const priceSlide = slides.findIndex(slide => slide.id === 'whatif');
  const back = $('.back');
  const forward = $('.forward');
  for (const btn of $$('.laser, .pen')) btn.disabled = false;
  const ink = setupInk(surface);
  stopTools = ink.stop;
  let lastIndex = -1;

  function refresh() {
    const { index, step, steps } = presenter.state();
    const end = index === slides.length - 1 && step === steps;
    if (index !== lastIndex) {
      ink.reset();
      $('.pages').textContent = (index + 1) + ' / ' + slides.length;
      $('.open').href = example + '#' + (index + 1);
      lastIndex = index;
    }
    back.disabled = index === 0 && step === 0;
    forward.disabled = end;
    hint.textContent = index === priceSlide ? hint.dataset.price : defaultHint;
    ink.paint();
  }

  function handleShortcut(e) {
    if (demo.hidden || e.defaultPrevented) return false;
    if (e.metaKey && !e.altKey && !e.ctrlKey && !e.shiftKey) {
      const key = e.key.toLowerCase();
      if (key === 'p') {
        e.preventDefault();
        ink.togglePen();
        return true;
      }
      if (key === 'l') {
        e.preventDefault();
        ink.toggleLaser();
        return true;
      }
    }
    if (e.key === 'Escape' && surface.classList.contains('marking')) {
      e.preventDefault();
      ink.stop();
      return true;
    }
    return false;
  }

  forward.addEventListener('click', presenter.next);
  back.addEventListener('click', presenter.prev);
  deck.addEventListener('slidechange', refresh);

  surface.addEventListener('keydown', e => {
    if (handleShortcut(e)) return;
    if (e.altKey || e.ctrlKey || e.metaKey) return;
    if (e.key === 'ArrowRight') presenter.next();
    else if (e.key === 'ArrowLeft') presenter.prev();
    else return;
    e.preventDefault();
  });
  deck.addEventListener('keydown', handleShortcut);
  document.addEventListener('keydown', e => {
    if (e.target instanceof Node && surface.contains(e.target)) return;
    handleShortcut(e);
  });

  if (!film) {
    const startDemo = e => {
      e?.preventDefault();
      if (e) track('try_demo', { link_text: tryDemo.textContent.trim().replace(/\s+/g, ' ') });
      ink.reset();
      if (priceSlide >= 0) presenter.goto(priceSlide);
      surface.focus({ preventScroll: true });
      demo.scrollIntoView({ block: 'center' });
    };
    tryDemo.addEventListener('click', startDemo);
    if (location.hash === '#demo') startDemo();
  }

  // Pause the 3D scenes while the showcase is hidden or off screen.
  deck.documentElement.toggleAttribute('data-paused', demo.hidden);
  new IntersectionObserver(([entry]) => {
    deck.documentElement.toggleAttribute('data-paused', demo.hidden || !entry.isIntersecting);
  }).observe(surface);

  refresh();
}

function ready(frame) {
  return new Promise(resolve => {
    const check = () => {
      if (frame.contentDocument?.querySelector('.slide') && frame.contentWindow?.OverPointDeck) {
        frame.removeEventListener('load', check);
        resolve();
      }
    };
    frame.addEventListener('load', check);
    check();
  });
}

ready(current).then(setupSlideshow);
