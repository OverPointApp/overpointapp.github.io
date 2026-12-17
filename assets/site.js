'use strict';

const $ = selector => document.querySelector(selector);
const $$ = selector => [...document.querySelectorAll(selector)];
const ko = document.documentElement.lang === 'ko';

// Navigation and the gallery work independently of the live preview.
const menu = $('.hamburger');
function toggleMenu(open) {
  menu.setAttribute('aria-expanded', String(open));
  $('.topbar').classList.toggle('menu-open', open);
}
menu.addEventListener('click', () => toggleMenu(menu.getAttribute('aria-expanded') !== 'true'));
document.addEventListener('click', e => {
  if (!menu.contains(e.target)) toggleMenu(false);
});
document.addEventListener('keydown', e => {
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
  const second = preview.contentDocument;
  const slides = [...deck.querySelectorAll('.slide')];
  const nextMode = $('.next-mode');
  const mirrorMode = $('.mirror-mode');
  const back = $('.back');
  const forward = $('.forward');
  const ink = setupInk(surface);
  const controls = [...deck.querySelectorAll('input')];
  let index = -1;
  let mirror = false;

  function sync() {
    const end = index === slides.length - 1;
    $('.end').hidden = mirror || !end;
    preview.contentWindow.showSlide(mirror ? index : index + 1);
    if (mirror) {
      for (const control of controls) {
        const copy = second.getElementById(control.id);
        copy.value = control.value;
        copy.dispatchEvent(new Event('input'));
      }
    }
    ink.paint();
  }

  function refresh() {
    const next = slides.findIndex(slide => slide.classList.contains('is-active'));
    if (index !== next) ink.reset();
    index = next;
    const position = (index + 1) + ' / ' + slides.length;
    $('.count').textContent = $('.pages').textContent = position;
    $('.notes').textContent = slides[index].querySelector('.notes').textContent;
    $('.notes').scrollTop = 0;
    $('.open').href = example + '#' + (index + 1);
    back.disabled = index === 0;
    forward.disabled = index === slides.length - 1;
    hint.textContent = defaultHint;
    if (index === 1) {
      if (mirror) hint.textContent = ko ? '슬라이더를 움직여 청중 화면도 함께 바뀌는지 보세요.' : 'Drag the slider to see the audience’s chart change with yours.';
      else hint.textContent = ko ? '청중 화면을 선택한 뒤 슬라이더를 움직여 보세요.' : 'Select Audience, then drag the slider on the slide.';
    }
    sync();
  }

  function setMode(value) {
    mirror = value;
    mirrorMode.setAttribute('aria-pressed', String(mirror));
    nextMode.setAttribute('aria-pressed', String(!mirror));
    surface.classList.toggle('mirroring', mirror);
    refresh();
  }
  function show(i) { current.contentWindow.showSlide(i); }

  function startDemo(e) {
    e?.preventDefault();
    ink.reset();
    show(1);
    setMode(true);
    surface.focus({preventScroll: true});
    $('#demo').scrollIntoView({block: 'center'});
  }

  nextMode.addEventListener('click', () => setMode(false));
  mirrorMode.addEventListener('click', () => setMode(true));
  forward.addEventListener('click', () => show(index + 1));
  back.addEventListener('click', () => show(index - 1));
  tryDemo.addEventListener('click', startDemo);
  deck.addEventListener('slidechange', refresh);
  deck.addEventListener('input', () => {
    if (mirror) sync();
    else setMode(true);
  });
  surface.addEventListener('keydown', e => {
    if (e.altKey || e.ctrlKey || e.metaKey) return;
    if (e.key === 'ArrowRight') show(index + 1);
    else if (e.key === 'ArrowLeft') show(index - 1);
    else if (e.key === 'Escape') ink.stop();
    else return;
    e.preventDefault();
  });
  refresh();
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
  if (typeof current.contentWindow.showSlide === 'function' && typeof preview.contentWindow.showSlide === 'function') setupPresenter();
});
