# -*- coding: utf-8 -*-
"""
biaobai.html.py

直接运行这个文件：
    python biaobai.html.py

它会在同目录下生成一个 biaobai.html，并自动用浏览器打开。
代码全部看得见，想改哪句就改哪句。
"""

import os
import sys
import pathlib
import webbrowser

# ============================================================
# 下面是网页的全部代码 —— 想改文案/颜色，直接在这里改
# ============================================================
HTML = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>想对你说一句话 ❤</title>
<style>
  /* 这三个变量由 JS 运行时写入，这里先声明一下，让编辑器别报错 */
  :root { --dx: 0px; --dy: 0px; --rot: 0deg; }

  * { margin: 0; padding: 0; box-sizing: border-box; }

  body {
    min-height: 100vh;
    background: radial-gradient(ellipse at 50% 0%, #ffe4ec 0%, #ffc9d9 40%, #f7a8c0 75%, #e98aa8 100%);
    font-family: "PingFang SC", "Microsoft YaHei", "Noto Sans SC", sans-serif;
    display: flex; align-items: center; justify-content: center;
    overflow: hidden; padding: 20px; position: relative;
  }

  .bg { position: fixed; inset: 0; overflow: hidden; pointer-events: none; z-index: 0; }
  .bg span {
    position: absolute; bottom: -50px; color: rgba(255,255,255,.7);
    animation: up linear infinite;
  }
  @keyframes up {
    0%   { transform: translateY(0) rotate(0) scale(.8); opacity: 0; }
    12%  { opacity: .9; }
    90%  { opacity: .4; }
    100% { transform: translateY(-110vh) rotate(320deg) scale(1.2); opacity: 0; }
  }

  .card {
    position: relative; z-index: 2;
    width: 100%; max-width: 460px;
    background: rgba(255,255,255,.86);
    backdrop-filter: blur(12px);
    border: 1px solid rgba(255,255,255,.9);
    border-radius: 24px;
    box-shadow: 0 22px 56px rgba(190,70,110,.26);
    padding: 38px 30px 34px; text-align: center;
  }

  .view { display: none; }
  .view.on { display: block; animation: in .5s ease both; }
  @keyframes in { from { opacity: 0; transform: translateY(14px); } to { opacity: 1; transform: none; } }

  h1 {
    font-family: "Songti SC", "SimSun", serif;
    font-size: 26px; color: #a12c4e; line-height: 1.5; margin-bottom: 10px;
  }
  .sub { font-size: 14px; color: #b96a84; line-height: 1.9; margin-bottom: 26px; }

  input {
    width: 100%; padding: 14px 18px; font-size: 16px; font-family: inherit;
    color: #a12c4e; background: #fff; text-align: center;
    border: 2px solid #ffc8d6; border-radius: 14px; outline: none; transition: .25s;
  }
  input::placeholder { color: #dfa6b8; }
  input:focus { border-color: #ff85a8; box-shadow: 0 0 0 4px rgba(255,133,168,.18); }

  .btn {
    display: inline-flex; align-items: center; justify-content: center;
    border: none; cursor: pointer; font-family: inherit;
    font-size: 16px; letter-spacing: 2px; border-radius: 999px;
    padding: 14px 32px; transition: transform .2s, box-shadow .25s;
  }
  .btn-main {
    width: 100%; margin-top: 18px; color: #fff;
    background: linear-gradient(135deg, #ff7aa2, #e8557f);
    box-shadow: 0 10px 24px rgba(232,85,127,.38);
  }
  .btn-main:hover { transform: translateY(-2px); box-shadow: 0 14px 30px rgba(232,85,127,.48); }
  .btn-main:active { transform: scale(.98); }

  .type-box { min-height: 104px; display: flex; align-items: center; justify-content: center; padding: 4px 0 12px; }
  .type-text {
    font-family: "Songti SC", "SimSun", serif;
    font-size: 19px; line-height: 1.85; color: #8e2745; font-weight: 600; white-space: pre-wrap;
  }
  .caret {
    display: inline-block; width: 2px; height: 1.05em; background: #e8557f;
    vertical-align: -0.16em; margin-left: 2px; animation: blink .8s steps(1) infinite;
  }
  @keyframes blink { 50% { opacity: 0; } }

  .heart-box {
    font-family: "Courier New", monospace;
    font-size: 7px; line-height: 1.05; color: #e8557f;
    white-space: pre; text-align: left; display: inline-block;
    margin: 6px 0 18px; min-height: 118px;
  }
  .heart-box span { display: block; opacity: 0; animation: drop .3s ease forwards; }
  @keyframes drop { from { opacity: 0; transform: translateY(-6px); } to { opacity: 1; transform: none; } }

  .btn-area { position: relative; height: 76px; margin-top: 4px; }
  .yes, .no { position: absolute; top: 8px; }
  .yes { left: 6%; z-index: 3; color: #fff; background: linear-gradient(135deg,#ff7aa2,#e8557f); box-shadow: 0 10px 22px rgba(232,85,127,.4); }
  .yes:hover { transform: translateY(-2px) scale(1.05); }
  .no {
    right: 6%; color: #b96a84; background: #fff; border: 2px solid #ffcbdb;
    box-shadow: 0 6px 16px rgba(200,120,150,.18); z-index: 2;
    transition: left .28s cubic-bezier(.3,1.6,.5,1), top .28s cubic-bezier(.3,1.6,.5,1);
  }

  .big { display: inline-block; font-size: 56px; line-height: 1; margin-bottom: 14px; animation: beat 1.15s ease-in-out infinite; }
  @keyframes beat { 0%,100% { transform: scale(1); } 18% { transform: scale(1.18); } 36% { transform: scale(.96); } 54% { transform: scale(1.1); } }
  .ok-name { font-family: "Songti SC","SimSun",serif; font-size: 21px; color: #a12c4e; margin-bottom: 10px; }
  .tip { font-size: 13px; color: #c08498; margin-top: 14px; letter-spacing: 1px; }

  .burst {
    position: fixed; z-index: 99; pointer-events: none; font-size: 20px;
    animation: bt 1.25s ease-out forwards;
  }
  @keyframes bt {
    0% { transform: translate(0,0) scale(.6); opacity: 1; }
    100% { transform: translate(var(--dx),var(--dy)) scale(1.25) rotate(var(--rot)); opacity: 0; }
  }

  @media (max-width: 400px) {
    .card { padding: 30px 20px; border-radius: 20px; }
    h1 { font-size: 21px; }
    .type-text { font-size: 17px; }
    .heart-box { font-size: 6px; }
  }
</style>
</head>
<body>

<div class="bg" id="bg"></div>

<div class="card">

  <div class="view on" id="v1">
    <h1>有句话，想只对你说</h1>
    <p class="sub">先告诉我你的名字吧</p>
    <input type="text" id="name" placeholder="输入 TA 的名字" maxlength="12" autocomplete="off">
    <button class="btn btn-main" id="startBtn">开 始</button>
  </div>

  <div class="view" id="v2">
    <div class="type-box"><p class="type-text" id="typeText"></p></div>
    <div class="heart-box" id="heartBox"></div>
    <div class="btn-area" id="btns">
      <button class="btn yes" id="yesBtn">愿 意</button>
      <button class="btn no" id="noBtn">再想想</button>
    </div>
  </div>

  <div class="view" id="v3">
    <span class="big">💖</span>
    <p class="ok-name" id="okName"></p>
    <p class="sub" id="okText">谢谢你愿意，往后的日子请多指教。</p>
    <p class="tip" id="musicTip">🎵 音乐已为你响起</p>
    <button class="btn btn-main" id="againBtn">再听一次</button>
  </div>

</div>

<script>
(function () {
  var box = document.getElementById('bg');
  var marks = ['❤', '💕', '💗', '♡'];
  for (var i = 0; i < 20; i++) {
    var s = document.createElement('span');
    s.textContent = marks[Math.floor(Math.random() * marks.length)];
    s.style.left = Math.random() * 100 + '%';
    s.style.fontSize = 14 + Math.random() * 22 + 'px';
    s.style.animationDuration = 10 + Math.random() * 12 + 's';
    s.style.animationDelay = -Math.random() * 18 + 's';
    s.style.opacity = (0.35 + Math.random() * 0.45).toFixed(2);
    box.appendChild(s);
  }
})();

var views = { v1: document.getElementById('v1'), v2: document.getElementById('v2'), v3: document.getElementById('v3') };
function show(id) {
  for (var k in views) { views[k].classList.toggle('on', k === id); }
}

function typeWriter(el, text, speed, done) {
  el.innerHTML = '';
  var caret = document.createElement('span');
  caret.className = 'caret';
  el.appendChild(caret);
  var i = 0;
  (function step() {
    if (i >= text.length) {
      setTimeout(function () { caret.remove(); if (done) done(); }, 380);
      return;
    }
    var ch = text.charAt(i++);
    caret.insertAdjacentText('beforebegin', ch);
    setTimeout(step, ch === '\n' ? speed * 5 : speed);
  })();
}

var HEART = [
  '        ******      ******        ',
  '       ********    ********      ',
  '      **********  **********    ',
  '    *************************   ',
  '   ***************************  ',
  '  ***************************** ',
  ' ******************************* ',
  '  *****************************  ',
  '   ***************************   ',
  '    *************************    ',
  '      *********************      ',
  '         ***************        ',
  '            *********          ',
  '              ****            ',
  '               **             '
];

function drawHeart() {
  var box = document.getElementById('heartBox');
  box.innerHTML = '';
  HEART.forEach(function (line, i) {
    setTimeout(function () {
      var s = document.createElement('span');
      s.textContent = line;
      box.appendChild(s);
    }, i * 90);
  });
}

var area = document.getElementById('btns');
var noBtn = document.getElementById('noBtn');
var yesBtn = document.getElementById('yesBtn');
var NO_WORDS = ['再想想', '真的吗', '不要嘛', '点不到我', '再考虑下', '答应吧', '别拒绝'];
var dodgeCount = 0;

function dodge() {
  var aw = area.clientWidth, ah = area.clientHeight;
  var bw = noBtn.offsetWidth, bh = noBtn.offsetHeight;
  noBtn.style.left = Math.random() * Math.max(0, aw - bw) + 'px';
  noBtn.style.right = 'auto';
  noBtn.style.top = Math.random() * Math.max(0, ah - bh) + 'px';
  dodgeCount++;
  noBtn.textContent = NO_WORDS[dodgeCount % NO_WORDS.length];
  yesBtn.style.transform = 'scale(' + Math.min(1.35, 1 + dodgeCount * 0.045) + ')';
}
noBtn.addEventListener('mouseenter', dodge);
noBtn.addEventListener('click', function (e) { e.preventDefault(); dodge(); });
noBtn.addEventListener('touchstart', function (e) { e.preventDefault(); dodge(); }, { passive: false });

/* ================= 背景音乐设置 ================= */
var BGM_FILE = 'luoshengmen.mp3';   /* 和你文件夹里的文件名一模一样 */
var BGM_START = 152;                /* 2分32秒 = 高潮起点 */
var BGM_END = 180;                  /* 3分00秒 = 高潮终点，到点跳回开头循环 */

var bgm = null;

function initAudio() {}             /* 留空，别删，下面是点按钮时会调用 */

function setTip(txt) {
  var el = document.getElementById('musicTip');
  if (el) { el.textContent = txt; }
}

function playMelody() {
  if (!bgm) {
    bgm = new Audio(BGM_FILE);
    bgm.preload = 'auto';
    bgm.volume = 0.75;              /* 0 ~ 1 音量 */
    bgm.addEventListener('error', function () {
      setTip('⚠️ 没找到 ' + BGM_FILE + '，检查文件名和位置');
    });
    bgm.addEventListener('timeupdate', function () {
      if (BGM_END > BGM_START && bgm.duration > BGM_END && bgm.currentTime >= BGM_END) {
        bgm.currentTime = BGM_START;   /* 到了终点就跳回高潮开头，形成循环 */
      }
    });
  }

  /* 先把播放点定到高潮，但必须立刻 play() 才算“用户点了按钮”，
     否则浏览器会以自动播放为由拦下来 */
  var seek = function () {
    var d = bgm.duration;
    if (d && isFinite(d) && d > 0) {
      if (d <= BGM_START + 1) {
        bgm.currentTime = 0;          /* 文件本身就是剪好的高潮片段 */
        bgm.loop = true;
      } else {
        bgm.currentTime = BGM_START;
        bgm.loop = (BGM_END <= BGM_START);
      }
    }
  };

  bgm.loop = false;
  var p = bgm.play();
  if (p && p.then) {
    p.then(function () {
      if (bgm.duration && isFinite(bgm.duration)) { seek(); }
      else { bgm.addEventListener('loadedmetadata', seek, { once: true }); }
    }).catch(function (err) {
      setTip('⚠️ 播放被拦截：' + (err && err.name ? err.name : '未知'));
    });
  } else {
    seek();
  }
}

function stopMelody() {
  if (bgm) { bgm.pause(); }
}

function burst(n) {
  var emo = ['💖', '💕', '❤️', '💗', '💓'];
  for (var i = 0; i < n; i++) {
    var h = document.createElement('span');
    h.className = 'burst';
    h.textContent = emo[Math.floor(Math.random() * emo.length)];
    h.style.left = window.innerWidth / 2 + 'px';
    h.style.top = window.innerHeight / 2 + 'px';
    var a = Math.random() * Math.PI * 2;
    var d = 90 + Math.random() * 230;
    h.style.setProperty('--dx', Math.cos(a) * d + 'px');
    h.style.setProperty('--dy', Math.sin(a) * d + 'px');
    h.style.setProperty('--rot', (Math.random() * 720 - 360) + 'deg');
    h.style.animationDelay = Math.random() * 0.25 + 's';
    h.style.fontSize = 16 + Math.random() * 20 + 'px';
    document.body.appendChild(h);
    setTimeout(function () { h.remove(); }, 1700);
  }
}

var loverName = '';
var nameInput = document.getElementById('name');

function start() {
  loverName = nameInput.value.trim();
  if (!loverName) {
    nameInput.focus();
    nameInput.style.borderColor = '#ff5c85';
    setTimeout(function () { nameInput.style.borderColor = ''; }, 900);
    return;
  }
  initAudio();
  show('v2');

  noBtn.style.left = '';
  noBtn.style.right = '6%';
  noBtn.style.top = '8px';
  noBtn.textContent = '再想想';
  yesBtn.style.transform = 'scale(1)';
  dodgeCount = 0;

  typeWriter(
    document.getElementById('typeText'),
    loverName + '：\n\n我喜欢你，\n从很久以前就开始了。\n能不能，让我陪你久一点？',
    85,
    drawHeart
  );
}

document.getElementById('startBtn').addEventListener('click', start);
nameInput.addEventListener('keydown', function (e) { if (e.key === 'Enter') { start(); } });

document.getElementById('yesBtn').addEventListener('click', function () {
  burst(38);
  setTimeout(function () { burst(22); }, 400);
  document.getElementById('okName').textContent = loverName + '，余生请多指教 💌';
  show('v3');
  stopMelody();
  initAudio();
  playMelody();
});

document.getElementById('againBtn').addEventListener('click', function () {
  burst(14);
  stopMelody();
  initAudio();
  playMelody();
});
</script>
</body>
</html>
"""


# ============================================================
# 下面这段：把上面的 HTML 写成文件，再自动用浏览器打开
# ============================================================
def main():
    here = pathlib.Path(__file__).resolve().parent
    html_path = here / "biaobai.html"

    with open(html_path, "w", encoding="utf-8") as f:
        f.write(HTML)

    print("已生成网页：", html_path)

    # 顺手在控制台也画个爱心
    for line in [
        "   ******   ******   ",
        " ********* ********* ",
        "**********************",
        " ******************** ",
        "  ******************  ",
        "    **************    ",
        "      **********      ",
        "        ******        ",
    ]:
        print(line)

    # 打开网页：Windows 用 os.startfile 最稳（中文路径也不会丢）
    if sys.platform.startswith("win"):
        os.startfile(str(html_path))
    else:
        webbrowser.open(html_path.as_uri())

    print("浏览器已打开，看看页面吧 ~")


if __name__ == "__main__":
    main()
