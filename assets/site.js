'use strict';

const $ = selector => document.querySelector(selector);
const $$ = selector => [...document.querySelectorAll(selector)];
const languages = $('.language');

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

// Where there is a film, it takes the demo's place until the visitor asks for the demo.
const film = $('.film');
if (film) {
  const video = film.querySelector('video');
  const play = film.querySelector('button');
  const demo = $('#demo');
  function swap(showDemo) {
    video.pause();
    film.hidden = showDemo;
    demo.hidden = !showDemo;
    if (showDemo) demo.querySelectorAll('iframe').forEach(frame => { frame.loading = 'eager'; });
  }
  // The demo frames wait until now to load. The link sets #demo, so setupPresenter starts the demo when they are ready.
  $('#try').addEventListener('click', () => swap(true));
  $('.watch').addEventListener('click', e => {
    e.preventDefault();
    swap(false);
    history.replaceState(null, '', '#film');
    film.scrollIntoView({ block: 'center' });
    (play.hidden ? video : play).focus({ preventScroll: true });
  });
  if (location.hash === '#demo') swap(true);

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

function setupTimer() {
  let elapsed = 0;
  let started = 0;
  let ticker;
  const start = $('.start');
  function render() {
    const time = elapsed + (ticker ? performance.now() - started : 0);
    const seconds = Math.floor(time / 1000);
    const pad = n => String(n).padStart(2, '0');
    $('.clock').textContent = pad(Math.floor(seconds / 60)) + ':' + pad(seconds % 60);
  }
  start.addEventListener('click', () => {
    if (ticker) {
      elapsed += performance.now() - started;
      clearInterval(ticker);
      ticker = null;
    } else {
      started = performance.now();
      ticker = setInterval(render, 250);
    }
    start.setAttribute('aria-pressed', String(Boolean(ticker)));
    render();
  });
  $('.reset').addEventListener('click', () => {
    elapsed = 0;
    started = performance.now();
    render();
  });
}

// Coordinates are normalized, so drawings stay aligned on both display sizes.
function setupInk(surface) {
  const [canvas, audience] = $$('.drawing');
  let tool = null;
  let paths = [];
  let pointer = null;
  let stroke = null;
  const pen = $('.pen');
  const laser = $('.laser');
  const clear = $('.clear');
  function draw(layer, visible) {
    const ctx = layer.getContext('2d');
    const {width, height} = layer;
    ctx.clearRect(0, 0, width, height);
    if (!visible) return;
    ctx.strokeStyle = '#ff9946';
    ctx.lineWidth = width * .006;
    ctx.lineCap = ctx.lineJoin = 'round';
    for (const points of paths) {
      ctx.beginPath();
      ctx.moveTo(points[0][0] * width, points[0][1] * height);
      for (const [x, y] of points) ctx.lineTo(x * width, y * height);
      ctx.stroke();
    }
    if (pointer) {
      const [x, y] = pointer;
      const r = width * .009;
      ctx.save();
      ctx.shadowColor = '#ff1800';
      ctx.shadowBlur = r * 2;
      ctx.fillStyle = '#ff411e';
      ctx.strokeStyle = '#ffe3ce';
      ctx.lineWidth = r * .3;
      ctx.beginPath();
      ctx.arc(x * width, y * height, r, 0, 2 * Math.PI);
      ctx.fill();
      ctx.stroke();
      ctx.restore();
    }
  }
  function paint() {
    draw(canvas, true);
    draw(audience, surface.classList.contains('mirroring'));
    clear.hidden = paths.length === 0;
  }
  function select(next) {
    tool = next;
    pointer = stroke = null;
    pen.setAttribute('aria-pressed', String(tool === pen));
    laser.setAttribute('aria-pressed', String(tool === laser));
    surface.classList.toggle('marking', Boolean(tool));
    paint();
  }
  function position(e) {
    const rect = canvas.getBoundingClientRect();
    return [(e.clientX - rect.left) / rect.width, (e.clientY - rect.top) / rect.height];
  }
  const resize = new ResizeObserver(() => {
    for (const layer of [canvas, audience]) {
      const rect = layer.getBoundingClientRect();
      layer.width = Math.round(rect.width * Math.min(devicePixelRatio, 2));
      layer.height = Math.round(rect.height * Math.min(devicePixelRatio, 2));
    }
    paint();
  });
  resize.observe(canvas.parentElement);
  resize.observe(audience.parentElement);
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
    } else pointer = position(e);
    paint();
  });
  canvas.addEventListener('pointermove', e => {
    if (!e.isPrimary) return;
    if (tool === laser) pointer = position(e);
    else if (stroke) stroke.push(position(e));
    else return;
    paint();
  });
  for (const type of ['pointerleave','pointercancel','pointerup']) {
    canvas.addEventListener(type, () => {
      stroke = pointer = null;
      paint();
    });
  }
  return { paint, stop: () => select(null), reset() { paths = []; select(null); } };
}

const current = $('#current');
const preview = $('#preview');
const surface = $('.console');
const tryDemo = $('#try');
const hint = $('.hint');
const defaultHint = hint.textContent;
const example = $('.open').href;

function setupPresenter() {
  const deck = current.contentDocument;
  const presenter = current.contentWindow.OverPointDeck;
  const audience = preview.contentWindow.OverPointDeck;
  const slides = [...deck.querySelectorAll('.slide')];
  const priceSlide = slides.findIndex(slide => slide.id === 'whatif');
  const nextMode = $('.next-mode');
  const mirrorMode = $('.mirror-mode');
  const back = $('.back');
  const forward = $('.forward');
  const ink = setupInk(surface);
  let lastIndex = -1;
  let mirror = false;

  // Copy the camera, the tower controls and the coffee price in slide coordinates.
  function syncView() {
    if (mirror) audience.setView(presenter.getView());
  }

  function refresh() {
    const {index, step, steps} = presenter.state();
    const end = index === slides.length - 1 && step === steps;
    if (index !== lastIndex) {
      ink.reset();
      const paragraphs = slides[index].querySelectorAll('.notes p');
      $('.notes').textContent = [...paragraphs].map(p => p.textContent).join('\n');
      $('.notes').scrollTop = 0;
      const position = (index + 1) + ' / ' + slides.length;
      $('.count').textContent = $('.pages').textContent = position;
      $('.open').href = example + '#' + (index + 1);
      lastIndex = index;
    }
    back.disabled = index === 0 && step === 0;
    forward.disabled = end;
    $('.end').hidden = mirror || !end;
    hint.textContent = index === priceSlide ? hint.dataset.price : defaultHint;
    if (mirror) {
      audience.goto(index, step);
      syncView();
    } else if (!end) {
      if (step < steps) audience.goto(index, step + 1);
      else audience.goto(index + 1, 0);
    }
    ink.paint();
  }

  function setMode(value) {
    mirror = value;
    mirrorMode.setAttribute('aria-pressed', String(mirror));
    nextMode.setAttribute('aria-pressed', String(!mirror));
    surface.classList.toggle('mirroring', mirror);
    audience.setPreview(!mirror);
    refresh();
  }

  function startDemo(e) {
    e?.preventDefault();
    ink.reset();
    setMode(true);
    presenter.goto(priceSlide);
    surface.focus({preventScroll: true});
    $('#demo').scrollIntoView({block: 'center'});
  }

  nextMode.addEventListener('click', () => setMode(false));
  mirrorMode.addEventListener('click', () => setMode(true));
  forward.addEventListener('click', presenter.next);
  back.addEventListener('click', presenter.prev);
  tryDemo.addEventListener('click', startDemo);
  deck.addEventListener('slidechange', refresh);
  function interact() {
    if (mirror) syncView();
    else setMode(true);
  }
  deck.addEventListener('input', interact);
  deck.addEventListener('pricechange', syncView);
  deck.addEventListener('wheel', e => {
    if (e.target.closest('[data-scrub]')) interact();
  }, {passive: true});
  current.contentWindow.addEventListener('pointermove', e => {
    if (e.buttons === 1) interact();
    else syncView();
  });
  for (const event of ['pointerup', 'pointercancel', 'pointerleave']) {
    deck.addEventListener(event, syncView);
  }
  surface.addEventListener('keydown', e => {
    if (e.altKey || e.ctrlKey || e.metaKey) return;
    if (e.key === 'ArrowRight') presenter.next();
    else if (e.key === 'ArrowLeft') presenter.prev();
    else if (e.key === 'Escape') ink.stop();
    else return;
    e.preventDefault();
  });

  // Stop drawing the 3D scenes while the visitor is reading the rest of the page.
  new IntersectionObserver(([entry]) => {
    for (const frame of [current, preview]) {
      frame.contentDocument.documentElement.toggleAttribute('data-paused', !entry.isIntersecting);
    }
  }).observe(surface);
  setMode(false);
  if (location.hash === '#demo') startDemo();
}

setupTimer();
// Both frames must be ready before calling their navigation functions.
function ready(frame) {
  return new Promise(resolve => {
    if (frame.contentDocument?.querySelector('.slide') && frame.contentDocument.readyState === 'complete') resolve();
    else frame.addEventListener('load', resolve, { once: true });
  });
}
Promise.all([ready(current), ready(preview)]).then(() => {
  if (current.contentDocument && preview.contentDocument &&
      current.contentWindow.OverPointDeck && preview.contentWindow.OverPointDeck) setupPresenter();
});
