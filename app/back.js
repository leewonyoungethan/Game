// 게임 센터를 앱으로 설치해서 게임을 열었을 때만 보이는 작은 🏠 버튼 (아이폰 앱 화면에는 뒤로 가기 버튼이 없어서)
(function () {
  var standalone = (window.matchMedia && matchMedia('(display-mode: standalone)').matches) || navigator.standalone === true;
  if (!standalone || document.getElementById('appdev-home')) return;
  var a = document.createElement('a');
  a.id = 'appdev-home'; a.href = '../../'; a.setAttribute('aria-label', '게임 센터로 돌아가기'); a.textContent = '⌂';
  a.style.cssText = 'position:fixed;z-index:2147483647;left:calc(env(safe-area-inset-left,0px) + 8px);top:calc(env(safe-area-inset-top,0px) + 8px);' +
    'width:34px;height:34px;border-radius:50%;display:flex;align-items:center;justify-content:center;font:700 20px/1 system-ui,sans-serif;' +
    'color:#fff;background:rgba(10,10,20,.55);border:1px solid rgba(255,255,255,.35);text-decoration:none;opacity:.75;-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px)';
  (document.body || document.documentElement).appendChild(a);
})();
