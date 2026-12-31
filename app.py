<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Omni Assistant</title>
  <link rel="icon" type="image/svg+xml" href="data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI+PGRlZnM+PGxpbmVhckdyYWRpZW50IGlkPSJnIiB4MT0iMCUiIHkxPSIwJSIgeDI9IjEwMCUiIHkyPSIxMDAlIj48c3RvcCBvZmZzZXQ9IjAlIiBzdG9wLWNvbG9yPSIjNjBhNWZhIi8+PHN0b3Agb2Zmc2V0PSI1MCUiIHN0b3AtY29sb3I9IiNlODc5ZjkiLz48c3RvcCBvZmZzZXQ9IjEwMCUiIHN0b3AtY29sb3I9IiNmNDcyYjYiLz48L2xpbmVhckdyYWRpZW50PjwvZGVmcz48cGF0aCBmaWxsPSJ1cmwoI2cpIiBkPSJNMTIgMUMxMi43IDcuOCAxNi4yIDExLjMgMjMgMTJDMTYuMiAxMi43IDEyLjcgMTYuMiAxMiAyM0MxMS4zIDE2LjIgNy44IDEyLjcgMSAxMkM3LjggMTEuMyAxMS4zIDcuOCAxMiAxWiIvPjwvc3ZnPg==">
  <script>
    window.MathJax={tex:{inlineMath:new Array(new Array('$','$'),new Array('\\(','\\)')),displayMath:new Array(new Array('$$','$$'),new Array('\\[','\\]'))}};
    const sl=String.fromCharCode(47),h1="https:"+sl+sl+"cdnjs."+"cloudflare.com"+sl+"ajax"+sl+"libs"+sl,h2="https:"+sl+sl+"cdn."+"jsdelivr.net"+sl+"npm"+sl;
    new Array(h1+"marked"+sl+"4.3.0"+sl+"marked.min.js",h1+"mathjax"+sl+"3.2.2"+sl+"es5"+sl+"tex-mml-chtml.min.js",h2+"pdfjs-dist@3.11.174"+sl+"build"+sl+"pdf.min.js",h2+"mammoth@1.6.0"+sl+"mammoth.browser.min.js",h2+"xlsx@0.18.5"+sl+"dist"+sl+"xlsx.full.min.js",h2+"jszip@3.10.1"+sl+"dist"+sl+"jszip.min.js",h2+"html2pdf.js@0.10.1"+sl+"dist"+sl+"html2pdf.bundle.min.js",h2+"canvas-confetti@1.9.3"+sl+"dist"+sl+"confetti.browser.min.js").forEach(u=>{let s=document.createElement('script');s.src=u;document.head.appendChild(s)});
  </script>
  <style>
    :root{--g:linear-gradient(90deg,#60a5fa,#e879f9,#f472b6)}
    *{box-sizing:border-box;margin:0;padding:0;font-family:system-ui,-apple-system,sans-serif}
    body{position:relative;background:linear-gradient(135deg,#09122c,#1e3a8a 42%,#701a75 78%,#500724);color:#f8fafc;height:100dvh;display:flex;flex-direction:column;overflow:hidden}
    body::before,body::after{content:"";position:fixed;inset:0;pointer-events:none;z-index:0}
    body::before{background:radial-gradient(circle 1.5px at 8% 14%,#fff 50%,transparent),radial-gradient(circle 2px at 23% 11%,#fff 50%,transparent),radial-gradient(circle 1.5px at 12% 42%,rgba(255,255,255,.75) 50%,transparent),radial-gradient(circle 1.5px at 45% 26%,rgba(255,255,255,.65) 50%,transparent),radial-gradient(circle 2px at 6% 33%,rgba(196,181,253,.85) 50%,transparent);animation:twinkle 3.5s ease-in-out infinite alternate}
    body::after{background:radial-gradient(circle 1.2px at 15% 28%,rgba(147,197,253,.85) 50%,transparent),radial-gradient(circle 1.5px at 31% 22%,rgba(240,171,252,.8) 50%,transparent),radial-gradient(circle 1.2px at 38% 15%,rgba(147,197,253,.9) 50%,transparent),radial-gradient(circle 1.2px at 19% 52%,rgba(255,255,255,.65) 50%,transparent),radial-gradient(circle 1.5px at 52% 12%,rgba(255,255,255,.7) 50%,transparent);animation:twinkle 2.5s ease-in-out infinite alternate-reverse}
    .hd,#omni-box,.in-w{position:relative;z-index:1}
    @keyframes twinkle{0%{opacity:.25}100%{opacity:1}}
    .hd{padding:14px 24px;background:rgba(15,23,42,.45);backdrop-filter:blur(14px);border-bottom:1px solid rgba(236,72,153,.28);display:flex;justify-content:space-between;align-items:center}
    .hd h2{font-size:18px;background:var(--g);-webkit-background-clip:text;-webkit-text-fill-color:transparent}
    .hd small{font-size:11px;background:rgba(236,72,153,.2);color:#fbcfe8;padding:2px 8px;border-radius:10px;border:1px solid rgba(244,114,182,.5);-webkit-text-fill-color:#fbcfe8}
    .btn-n,.chip{background:rgba(15,23,42,.5);color:#f1f5f9;cursor:pointer;transition:.2s}
    .btn-n{border:1px solid rgba(96,165,250,.45);padding:7px 14px;border-radius:10px;font-size:13px}.btn-n:hover{border-color:#f472b6;background:rgba(236,72,153,.25);color:#fff}
    #omni-box{flex:1;overflow-y:auto;padding:20px 16px;display:flex;flex-direction:column}
    .cw,.in,.f-tag{width:100%;max-width:1100px;margin:0 auto}.cw{display:flex;flex-direction:column;gap:16px;flex:1}
    .w,.st-box,.orb,.at-b,.sb,.pdf-dl,.img-ld,.to-bot{display:flex;align-items:center;justify-content:center}
    .w,.img-ld{flex-direction:column}.w{margin:auto;text-align:center;gap:16px}.st-box{position:relative;width:68px;height:68px}
    .w-ring{position:absolute;inset:0;width:100%;height:100%;animation:ringIntro 1.35s cubic-bezier(.22,1,.36,1) 1 forwards}
    .w-st{width:44px;height:44px;filter:drop-shadow(0 0 18px rgba(236,72,153,.8));animation:starIntro 1.3s cubic-bezier(.22,1,.36,1) 1 forwards}
    .w-st2{position:absolute;top:2px;right:0;width:16px;height:16px;filter:drop-shadow(0 0 10px rgba(96,165,250,.95));opacity:0;animation:starPop .55s cubic-bezier(.34,1.56,.64,1) .98s forwards}
    @keyframes starIntro{0%,100%{transform:scale(1);filter:drop-shadow(0 0 18px rgba(236,72,153,.8))}25%,65%{transform:scale(1.4);filter:drop-shadow(0 0 28px rgba(236,72,153,1))}}
    @keyframes ringIntro{0%{transform:scale(.15) rotate(180deg);opacity:0}28%{transform:scale(1.2) rotate(180deg);opacity:1}62%{transform:scale(1.2) rotate(360deg);opacity:1}82%{transform:translate(24px,-20px) scale(.2) rotate(450deg);opacity:.9}100%{transform:translate(26px,-22px) scale(0) rotate(480deg);opacity:0}}
    @keyframes starPop{0%{transform:scale(0) rotate(-45deg);opacity:0}100%{transform:scale(1) rotate(0);opacity:1}}
    .w h1{font-size:26px;background:linear-gradient(90deg,#93c5fd,#f0abfc,#f9a8d4);-webkit-background-clip:text;-webkit-text-fill-color:transparent}
    .chips{display:flex;flex-wrap:wrap;justify-content:center;gap:8px}
    .chip{backdrop-filter:blur(10px);border:1px solid rgba(244,114,182,.35);padding:9px 15px;border-radius:20px;font-size:13.5px}.chip:hover{border-color:#60a5fa;background:rgba(59,130,246,.3);color:#fff}
    .chip.drop{animation:chipDrop .45s cubic-bezier(.22,1,.36,1) both}@keyframes chipDrop{0%{opacity:0;transform:translateY(-14px) scale(.96)}100%{opacity:1;transform:none}}
    .m{max-width:85%;padding:14px 18px;border-radius:16px;line-height:1.68;font-size:15px}
    .u{align-self:flex-end;background:linear-gradient(135deg,#2563eb,#db2777);color:#fff;white-space:pre-wrap;box-shadow:0 4px 18px rgba(219,39,119,.35)}
    .b{align-self:flex-start;background:rgba(15,23,42,.55);backdrop-filter:blur(14px);border:1px solid rgba(244,114,182,.3);width:100%;box-shadow:0 4px 20px rgba(0,0,0,.25)}
    .b h1,.b h2,.b h3{margin:12px 0 6px;color:#7dd3fc}.b strong{color:#fbcfe8}.b ul,.b ol{margin:0 0 8px 20px}.b p{margin-bottom:8px}
    .b hr{border:none;border-top:2px solid rgba(244,114,182,.55);margin:14px 0;border-radius:2px}
    .b table{border-collapse:collapse;width:100%;margin:8px 0;font-size:14px}.b th,.b td{border:1px solid rgba(244,114,182,.35);padding:6px 10px}.b th{background:rgba(15,23,42,.75);color:#f9a8d4}
    .code-wrap{margin:10px 0;border-radius:10px;overflow:hidden;border:1px solid rgba(96,165,250,.35);background:rgba(9,13,22,.85)}
    .code-hd{display:flex;justify-content:space-between;align-items:center;padding:6px 12px;background:rgba(30,41,59,.85);border-bottom:1px solid rgba(96,165,250,.25);font-size:12px;color:#93c5fd;text-transform:uppercase}
    .c-btn{display:inline-flex;align-items:center;gap:5px;background:rgba(15,23,42,.75);border:1px solid rgba(244,114,182,.4);color:#f1f5f9;padding:4px 10px;border-radius:7px;font-size:12px;cursor:pointer;text-transform:none;transition:.18s}.c-btn:hover{border-color:#60a5fa;background:rgba(59,130,246,.3);color:#fff}
    pre{background:rgba(9,13,22,.8);padding:10px;border-radius:8px;overflow-x:auto;margin:8px 0;font:13.5px monospace;border:1px solid rgba(96,165,250,.35)}.code-wrap pre{margin:0;border:none;border-radius:0;background:transparent;padding:12px}
    code{background:rgba(255,255,255,.12);padding:2px 5px;border-radius:4px;font-family:monospace}.code-wrap code{background:transparent;padding:0}
    .hl-k{color:#c084fc;font-weight:600}.hl-s{color:#86efac}.hl-c{color:#64748b;font-style:italic}.hl-n{color:#fdba74}
    .pdf-card{display:flex;align-items:center;justify-content:space-between;gap:14px;background:rgba(30,41,59,.88);border:1px solid rgba(244,114,182,.45);border-radius:16px;padding:14px 16px;margin:10px 0 14px;max-width:380px;box-shadow:0 6px 20px rgba(0,0,0,.3)}
    .pdf-info{min-width:0}.pdf-title{font-weight:600;font-size:15px;color:#f8fafc;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;margin-bottom:5px}
    .pdf-sub{display:flex;align-items:center;gap:6px;font-size:12px;color:#cbd5e1}.pdf-tag{background:#ef4444;color:#fff;font-weight:700;font-size:9.5px;padding:2px 5px;border-radius:4px}
    .pdf-dl,.at-b,.sb,.to-bot{border-radius:50%;cursor:pointer;flex-shrink:0;transition:.2s}
    .pdf-dl,.at-b{width:38px;height:38px;background:rgba(15,23,42,.7);border:1px solid rgba(148,163,184,.35);color:#cbd5e1}.pdf-dl:hover,.at-b:hover{border-color:#f472b6;color:#fff;background:rgba(236,72,153,.22)}
    .ld{display:inline-flex;align-items:center;gap:10px;color:#e2e8f0}.orb{position:relative;width:28px;height:28px}.cm{position:absolute;inset:0;animation:sp 1.2s linear infinite}.st{width:14px;height:14px;animation:pl 1.8s ease-in-out infinite}
    @keyframes pl{0%,100%{transform:scale(.9);filter:drop-shadow(0 0 4px rgba(96,165,250,.7))}50%{transform:scale(1.15);filter:drop-shadow(0 0 10px rgba(236,72,153,.95))}}@keyframes sp{to{transform:rotate(360deg)}}
    .img-ld{width:100%;max-width:440px;aspect-ratio:4/3;border-radius:14px;background:linear-gradient(110deg,rgba(30,41,59,.85) 30%,rgba(236,72,153,.28) 50%,rgba(96,165,250,.28) 65%,rgba(30,41,59,.85) 85%);background-size:200% 100%;animation:shimmer 1.6s linear infinite;border:1px solid rgba(244,114,182,.45);gap:12px;color:#fbcfe8;font-size:14px;box-shadow:inset 0 0 24px rgba(236,72,153,.15)}
    .img-ld svg{animation:brushFloat 1.5s ease-in-out infinite alternate;filter:drop-shadow(0 0 10px rgba(244,114,182,.8))}
    @keyframes shimmer{0%{background-position:200% 0}100%{background-position:-200% 0}}@keyframes brushFloat{0%{transform:translateY(0) rotate(-6deg) scale(.95)}100%{transform:translateY(-6px) rotate(6deg) scale(1.08)}}
    .gen-img{max-width:100%;border-radius:12px;display:block;box-shadow:0 4px 16px rgba(0,0,0,.35);animation:imgReveal .6s cubic-bezier(.22,1,.36,1) forwards}
    @keyframes imgReveal{0%{opacity:0;filter:blur(10px);transform:scale(.98)}100%{opacity:1;filter:blur(0);transform:scale(1)}}
    .to-bot{position:fixed;bottom:84px;left:50%;transform:translateX(-50%) translateY(10px);width:36px;height:36px;background:rgba(15,23,42,.88);backdrop-filter:blur(12px);border:1px solid rgba(244,114,182,.6);color:#f8fafc;opacity:0;pointer-events:none;z-index:15;box-shadow:0 4px 16px rgba(0,0,0,.45)}
    .to-bot.show{opacity:1;pointer-events:auto;transform:translateX(-50%) translateY(0)}.to-bot:hover{border-color:#60a5fa;background:rgba(59,130,246,.35)}
    .in-w{padding:12px 16px 18px}.in{position:relative;background:rgba(30,41,59,.72);backdrop-filter:blur(18px);border:1.5px solid rgba(244,114,182,.65);border-radius:26px;padding:6px 8px 6px 10px;display:flex;gap:8px;align-items:center;box-shadow:0 8px 32px rgba(0,0,0,.4),0 0 18px rgba(236,72,153,.25);transition:.25s}
    .in:focus-within{background:rgba(30,41,59,.88);border-color:#60a5fa;box-shadow:0 8px 32px rgba(0,0,0,.45),0 0 24px rgba(96,165,250,.45);transform:translateY(-1px)}
    .at-b.open{border-color:#f472b6;background:linear-gradient(135deg,rgba(59,130,246,.45),rgba(236,72,153,.45));color:#fff;transform:rotate(45deg);box-shadow:0 0 14px rgba(236,72,153,.55)}
    .plus-menu{position:absolute;bottom:calc(100% + 10px);left:0;background:rgba(15,23,42,.92);backdrop-filter:blur(18px);border:1px solid rgba(244,114,182,.55);border-radius:16px;padding:6px;display:none;flex-direction:column;gap:4px;min-width:170px;box-shadow:0 10px 30px rgba(0,0,0,.5);z-index:20;animation:popUp .22s cubic-bezier(.22,1,.36,1)}.plus-menu.show{display:flex}
    @keyframes popUp{0%{opacity:0;transform:translateY(8px) scale(.96)}100%{opacity:1;transform:none}}
    .pm-item{display:flex;align-items:center;gap:10px;background:transparent;border:none;color:#f1f5f9;padding:9px 12px;border-radius:11px;font-size:14px;cursor:pointer;transition:.18s}.pm-item:hover{background:rgba(236,72,153,.22);color:#fff}.pm-item.active{background:linear-gradient(135deg,rgba(59,130,246,.35),rgba(236,72,153,.35));color:#fbcfe8}.pm-item svg{color:#f472b6;flex-shrink:0}
    .m-badge,.f-pill{display:none;align-items:center;gap:6px;background:rgba(30,41,59,.85);border:1px solid rgba(244,114,182,.6);color:#fbcfe8;padding:4px 10px;border-radius:14px;font-size:12.5px;white-space:nowrap;flex-shrink:0}.m-badge.show{display:inline-flex}.m-badge button,.f-pill button{background:none;border:none;color:#f9a8d4;cursor:pointer;font-size:15px;font-weight:700;line-height:1}.f-tag{margin-bottom:8px;display:none}.f-pill{display:inline-flex}
    input{flex:1;min-width:0;background:transparent;border:none;color:#fff;font-size:15px;outline:none;padding:8px 0}input::placeholder{color:#cbd5e1}
    .sb{width:40px;height:40px;background:linear-gradient(135deg,#3b82f6,#ec4899);color:#fff;border:1px solid rgba(255,255,255,.3);box-shadow:0 0 14px rgba(236,72,153,.5);transition:transform .25s cubic-bezier(.34,1.56,.64,1),box-shadow .25s}
    .sb:hover:not(:disabled){transform:scale(1.05);box-shadow:0 0 22px rgba(96,165,250,.75)}.sb:hover:not(:disabled) svg{transform:translateY(-2px);transition:.2s}.sb:disabled{opacity:.45;cursor:not-allowed}
    @media(max-width:640px){.hd{padding:10px 14px}.m{max-width:94%;padding:11px 14px}.at-b{width:34px;height:34px}.sb{width:36px;height:36px}input{font-size:16px}}
  </style>
</head>
<body>
  <svg width="0" height="0" style="position:absolute">
    <defs>
      <linearGradient id="og" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#60a5fa"/><stop offset="50%" stop-color="#e879f9"/><stop offset="100%" stop-color="#f472b6"/></linearGradient>
      <symbol id="i-star" viewBox="0 0 24 24"><path fill="url(#og)" d="M12 1C12.7 7.8 16.2 11.3 23 12C16.2 12.7 12.7 16.2 12 23C11.3 16.2 7.8 12.7 1 12C7.8 11.3 11.3 7.8 12 1Z"/></symbol>
      <symbol id="i-img" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="3"/><circle cx="8.5" cy="8.5" r="1.5"/><polyline points="21 15 16 10 5 21"/></symbol>
    </defs>
  </svg>
  <div class="hd"><h2>✦ Omni <small>Alpha</small></h2><button class="btn-n" id="omni-nc">+ Cuộc trò chuyện mới</button></div>
  <div id="omni-box"><div class="cw" id="cw"></div></div>
  <button type="button" id="to-bot" class="to-bot" title="Cuộn xuống cuối"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="12" y1="5" x2="12" y2="19"/><polyline points="19 12 12 19 5 12"/></svg></button>
  <div class="in-w">
    <div id="f-tag" class="f-tag"><span class="f-pill"><span id="f-name"></span><button type="button" id="f-rm">×</button></span></div>
    <div class="in">
      <input type="file" id="omni-f" hidden accept="image/*,.pdf,.docx,.xlsx,.xls,.pptx,.txt,.py,.html,.css,.js,.json,.md,.csv">
      <input type="file" id="omni-c" hidden accept="image/*" capture="environment">
      <div id="plus-menu" class="plus-menu">
        <button type="button" id="omni-ab" class="pm-item"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21.44 11.05l-9.19 9.19a6 6 0 0 1-8.49-8.49l9.19-9.19a4 4 0 0 1 5.66 5.66l-9.2 9.19a2 2 0 0 1-2.83-2.83l8.49-8.48"/></svg><span>Đính kèm</span></button>
        <button type="button" id="omni-cb" class="pm-item"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M23 19a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4l2-3h6l2 3h4a2 2 0 0 1 2 2z"/><circle cx="12" cy="13" r="4"/></svg><span>Camera</span></button>
        <button type="button" id="omni-ib" class="pm-item"><svg width="16" height="16"><use href="#i-img"/></svg><span>Tạo ảnh</span></button>
      </div>
      <button type="button" id="omni-plus" class="at-b" title="Tiện ích"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg></button>
      <span id="img-badge" class="m-badge"><svg width="13" height="13"><use href="#i-img"/></svg><span>Tạo ảnh</span><button type="button" id="img-off">×</button></span>
      <input id="omni-p" placeholder="Hỏi bất cứ điều gì..." autocomplete="off">
      <button id="omni-sb" class="sb"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="12" y1="19" x2="12" y2="5"/><polyline points="5 12 12 5 19 12"/></svg></button>
    </div>
  </div>
  <script>
    const $=id=>document.getElementById(id),K='omni_lite_chat';
    let h=JSON.parse(sessionStorage.getItem(K)||'[]'),tw,atFile=null,imgMode=0,lastImg=null;
    const bx=$('omni-box'),cw=$('cw'),ip=$('omni-p'),sb=$('omni-sb'),fi=$('omni-f'),fc=$('omni-c'),ft=$('f-tag'),fn=$('f-name'),ib=$('omni-ib'),pb=$('omni-plus'),pm=$('plus-menu'),bd=$('img-badge'),tb=$('to-bot');
    const isNearBot=()=>bx.scrollHeight-bx.scrollTop-bx.clientHeight<60,scrollBot=(s=false)=>bx.scrollTo({top:bx.scrollHeight,behavior:s?'smooth':'auto'});
    bx.onscroll=()=>tb.classList.toggle('show',!isNearBot());tb.onclick=()=>scrollBot(true);
    const qs=new Array('Xin chào, tôi có thể giúp gì cho bạn?','Chúng ta nên bắt đầu từ đâu nhỉ?','Hôm nay bạn đang tò mò về điều gì?','Bạn đang muốn khám phá ý tưởng gì nào?');
    const imgQs=new Array('Hôm nay bạn muốn Omni vẽ bức tranh gì nào?','Hãy mô tả thế giới trong trí tưởng tượng của bạn!','Bạn muốn biến ý tưởng nào thành hình ảnh?');
    const chatChips=new Array(new Array('Gợi nhắc kiến thức','Ôn lại 7 hằng đẳng thức đáng nhớ'),new Array('Lên ý tưởng','Gợi ý 5 ý tưởng quà tặng sinh nhật độc đáo'),new Array('Khám phá khoa học','Tại sao bầu trời lại có màu xanh nhỉ?'));
    const imgChips=new Array(new Array('Phong cảnh anime','Thành phố tương lai lung linh ánh đèn neon dưới bầu trời đầy sao theo phong cách anime'),new Array('Thú cưng dễ thương','Một chú mèo dễ thương đang nằm phơi nắng ấm áp bên bệ cửa sổ đầy hoa'),new Array('Thế giới kỳ ảo','Một thư viện cổ kính khổng lồ với những cuốn sách phát sáng bay lơ lửng'));
    const st='\x3cdiv class="st-box">\x3csvg class="w-ring" style="overflow:visible" viewBox="0 0 68 68">\x3ccircle cx="34" cy="34" r="32" fill="none" stroke="url(#og)" stroke-width="2.2" stroke-linecap="round" stroke-dasharray="50 151"/>\x3c/svg>\x3csvg class="w-st">\x3cuse href="#i-star"/>\x3c/svg>\x3csvg class="w-st2">\x3cuse href="#i-star"/>\x3c/svg>\x3c/div>';
    const ld=t=>'\x3cdiv class="ld">\x3cdiv class="orb">\x3csvg class="cm" viewBox="0 0 36 36">\x3ccircle cx="18" cy="18" r="14" fill="none" stroke="url(#og)" stroke-width="2.5" stroke-dasharray="44 44"/>\x3c/svg>\x3csvg class="st">\x3cuse href="#i-star"/>\x3c/svg>\x3c/div>\x3cspan>'+t+'\x3c/span>\x3c/div>';
    const imgLd=t=>'\x3cdiv class="img-ld">\x3csvg width="36" height="36" style="color:#f472b6">\x3cuse href="#i-img"/>\x3c/svg>\x3cspan>'+t+'\x3c/span>\x3c/div>';
    const svgCopy='\x3csvg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">\x3crect x="9" y="9" width="13" height="13" rx="2"/>\x3cpath d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/>\x3c/svg>';
    const svgDl='\x3csvg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">\x3cpath d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/>\x3cpolyline points="7 10 12 15 17 10"/>\x3cline x1="12" y1="15" x2="12" y2="3"/>\x3c/svg>';
    const toggleMenu=f=>{const o=f!==undefined?f:!pm.classList.contains('show');pm.classList.toggle('show',o);pb.classList.toggle('open',o)};
    pb.onclick=e=>{e.stopPropagation();toggleMenu()};document.addEventListener('click',e=>{if(!pm.contains(e.target)&&e.target!==pb)toggleMenu(false)});
    function typeGreeting(){const el=$('omni-q');if(!el)return;clearInterval(tw);el.textContent='';const list=imgMode?imgQs:qs,q=list[Math.floor(Math.random()*list.length)];let i=0;tw=setInterval(()=>{if(!el||i>=q.length)return clearInterval(tw);el.textContent+=q[i++]},32)}
    function updateChips(){const list=imgMode?imgChips:chatChips;cw.querySelectorAll('.chip').forEach((b,i)=>{const it=list[i];if(it){b.textContent=it[0];b.dataset.t=it[1];b.classList.remove('drop');void b.offsetWidth;b.style.animationDelay=i*.1+'s';b.classList.add('drop')}})}
    function setImgMode(v){imgMode=v?1:0;ib.classList.toggle('active',imgMode);bd.classList.toggle('show',imgMode);ip.placeholder=imgMode?'Mô tả bức ảnh bạn muốn Omni tạo...':'Hỏi bất cứ điều gì...';updateChips();typeGreeting();ip.focus()}
    ib.onclick=()=>{toggleMenu(false);setImgMode(!imgMode)};$('img-off').onclick=()=>setImgMode(0);
    function warnTooLong(name){ft.style.display='none';fi.value='';atFile=null;$('omni-w')?.remove();cw.insertAdjacentHTML('beforeend','\x3cdiv class="m u">📄 [Đính kèm: '+name+']\x3c/div>\x3cdiv class="m b">Xin lỗi, tệp này có nội dung quá dài nên nằm ngoài khả năng xử lý hiện tại của tôi. Bạn vui lòng chọn tệp ngắn hơn nhé!\x3c/div>');scrollBot()}
    $('omni-ab').onclick=()=>{toggleMenu(false);fi.click()};$('omni-cb').onclick=()=>{toggleMenu(false);fc.click()};$('f-rm').onclick=()=>{atFile=null;fi.value='';ft.style.display='none'};
    fc.onchange=()=>{const f=fc.files[0];if(f){const dt=new DataTransfer();dt.items.add(f);fi.files=dt.files;fi.onchange();fc.value=''}};
    fi.onchange=async()=>{
      const f=fi.files[0];if(!f)return;if(imgMode)setImgMode(0);fn.textContent='⏳ Đang xử lý '+f.name+'...';ft.style.display='block';
      try{
        let nm=f.name.toLowerCase(),txt='';
        if(/\.(png|jpe?g|webp)$/.test(nm)){const url=URL.createObjectURL(f),im=new Image();await new Promise((r,j)=>{im.onload=r;im.onerror=j;im.src=url});const sc=Math.min(1,1024/Math.max(im.width,im.height)),cv=document.createElement('canvas');cv.width=im.width*sc;cv.height=im.height*sc;cv.getContext('2d').drawImage(im,0,0,cv.width,cv.height);URL.revokeObjectURL(url);atFile={name:f.name,img:cv.toDataURL('image/jpeg',.85)};fn.textContent='🖼️ '+f.name;ip.focus();return}
        else if(nm.endsWith('.pdf')){pdfjsLib.GlobalWorkerOptions.workerSrc=h2+'pdfjs-dist@3.11.174'+sl+'build'+sl+'pdf.worker.min.js';const pdf=await pdfjsLib.getDocument(await f.arrayBuffer()).promise;for(let i=1;i<=pdf.numPages;i++){txt+=(await(await pdf.getPage(i)).getTextContent()).items.map(s=>s.str).join(' ')+'\n';if(txt.length>1e5)return warnTooLong(f.name)}}
        else if(nm.endsWith('.docx'))txt=(await mammoth.extractRawText({arrayBuffer:await f.arrayBuffer()})).value;
        else if(/\.(xlsx|xls)$/.test(nm)){const wb=XLSX.read(await f.arrayBuffer(),{type:'array'});wb.SheetNames.forEach(s=>txt+='--- Sheet: '+s+' ---\n'+XLSX.utils.sheet_to_csv(wb.Sheets[s])+'\n')}
        else if(nm.endsWith('.pptx')){const zip=await JSZip.loadAsync(await f.arrayBuffer());for(const s of Object.keys(zip.files).filter(k=>/^ppt\/slides\/slide\d+\.xml$/.test(k)).sort((a,b)=>a.match(/\d+/)[0]-b.match(/\d+/)[0])){const doc=new DOMParser().parseFromString(await zip.files[s].async('text'),'text/xml');txt+='[Slide '+s.match(/\d+/)[0]+']: '+Array.from(doc.getElementsByTagName('a:t')).map(t=>t.textContent).join(' ')+'\n'}}
        else txt=await f.text();
        if(txt.length>1e5)return warnTooLong(f.name);atFile={name:f.name,text:txt};fn.textContent='📄 '+f.name;ip.focus();
      }catch(e){ft.style.display='none';alert('Lỗi đọc tệp: '+e)}
    };
    const renderMath=el=>{if(window.MathJax?.startup?.promise)MathJax.startup.promise.then(()=>MathJax.typesetPromise(new Array(el))).catch(()=>{});else setTimeout(()=>renderMath(el),300)};
    const fmt=s=>{let mb=new Array(),c=s.replace(/\x3cend_of_turn>|!\[.*?\]\(.*?\)|【.*?】/g,'').replace(/(\$\$[\s\S]*?\$\$|\\\[[\s\S]*?\\\]|\\\([\s\S]*?\\\)|\$[^\$\n]+?\$)/g,m=>'MATHBLOCK'+(mb.push(m)-1)+'ENDMATH'),html=window.marked?.parse?marked.parse(c):c.replace(/^---+\s*\n?/gm,'\x3chr>').replace(/^\s*###\s+(.*$)/gm,'\x3ch3>$1\x3c/h3>').replace(/^\s*##\s+(.*$)/gm,'\x3ch2>$1\x3c/h2>').replace(/^\s*[\*\-]\s+(.*$)/gm,'\x3cdiv style="padding-left:14px;margin:4px 0">• $1\x3c/div>').replace(/\*\*(.*?)\*\*/g,'\x3cstrong>$1\x3c/strong>').replace(/\*([^*]+)\*/g,'\x3cem>$1\x3c/em>').replace(/>\n+/g,'>').replace(/\n{2,}/g,'\x3cbr>\x3cbr>').replace(/\n/g,'\x3cbr>');return html.replace(/MATHBLOCK(\d+)ENDMATH/g,(_,i)=>mb[i])};
    function renderBot(el,rawTxt,isFile){
      if(isFile||rawTxt.includes('===PDF_CONTENT===')){
        const p=rawTxt.includes('===PDF_CONTENT===')?rawTxt.split('===PDF_CONTENT==='):rawTxt.split(/\n(?=#+\s|\d+\.\s)/),p0=p[0]||'',title=(p0.match(/TITLE:\s*(.+)/i)?.[1]||'Tai_Lieu_Omni').trim().replace(/[\\/:*?"<>|]/g,'_'),sum=p0.replace(/TITLE:\s*.+/i,'').trim(),body=(p.slice(1).join('\n')||sum).replace(/Tài liệu được tổng hợp.*/gi,'').trim();
        el.innerHTML='\x3cp>Đây là tệp của bạn:\x3c/p>\x3cdiv class="pdf-card">\x3cdiv class="pdf-info">\x3cdiv class="pdf-title">'+title+'\x3c/div>\x3cdiv class="pdf-sub">\x3cspan class="pdf-tag">PDF\x3c/span>\x3cspan>PDF\x3c/span>\x3c/div>\x3c/div>\x3cbutton type="button" class="pdf-dl" title="Tải PDF về máy">'+svgDl+'\x3c/button>\x3c/div>'+fmt(sum);
        el.querySelector('.pdf-dl').onclick=function(){this.style.opacity='.5';const box=document.createElement('div');box.innerHTML='\x3cdiv style="font-family:\'Segoe UI\',system-ui,sans-serif;padding:28px 32px;color:#1e293b;line-height:1.7;background:#fff">\x3cdiv style="border-bottom:3px solid #ec4899;padding-bottom:14px;margin-bottom:22px;display:flex;justify-content:space-between;align-items:flex-end">\x3cdiv style="font-size:22px;font-weight:800;color:#0f172a">'+title+'\x3c/div>\x3cdiv style="font-size:11px;color:#64748b">'+new Date().toLocaleDateString('vi-VN')+'\x3c/div>\x3c/div>\x3cstyle>.p-bd h1,.p-bd h2{color:#1d4ed8;font-size:17px;margin:18px 0 8px;padding:4px 10px;border-left:4px solid #ec4899;background:#fdf2f8;border-radius:0 6px 6px 0;break-after:avoid}.p-bd h3{color:#0f172a;font-size:15px;margin:12px 0 6px;break-after:avoid}.p-bd h1,.p-bd h2,.p-bd h3,.p-bd p,.p-bd li,.p-bd tr{break-inside:avoid}.p-bd p{margin-bottom:10px}.p-bd ul,.p-bd ol{margin:0 0 12px 22px}.p-bd li{margin-bottom:5px}.p-bd strong{color:#be185d}.p-bd table{border-collapse:collapse;width:100%;margin:14px 0;font-size:13.5px}.p-bd th{background:#1e3a8a;color:#fff;padding:9px 12px;text-align:left}.p-bd td{border:1px solid #cbd5e1;padding:8px 12px}.p-bd tr:nth-child(even) td{background:#f8fafc}\x3c/style>\x3cdiv class="p-bd">'+fmt(body)+'\x3c/div>\x3c/div>';html2pdf().set({margin:8,filename:title+'.pdf',image:{type:'jpeg',quality:.98},html2canvas:{scale:2},jsPDF:{unit:'mm',format:'a4',orientation:'portrait'},pagebreak:{mode:new Array('css','legacy')}}).from(box).save().then(()=>this.style.opacity='1')};
      }else el.innerHTML=fmt(rawTxt);
      el.querySelectorAll('pre').forEach(pre=>{if(pre.parentElement.classList.contains('code-wrap'))return;const cd=pre.querySelector('code'),lang=(cd?.className.match(/language-(\w+)/)?.[1]||'code').toLowerCase(),w=document.createElement('div');if(cd)cd.innerHTML=cd.innerHTML.replace(/(&quot;.*?&quot;|&#39;.*?&#39;|".*?"|'.*?'|#.*$|\/\/.*$|\b(?:def|class|return|if|elif|else|for|while|in|import|from|as|try|except|with|pass|break|continue|lambda|async|await|const|let|var|function|export|default|new|this)\b|\b(?:True|False|None|true|false|null|undefined|\d+(?:\.\d+)?)\b)/gm,m=>/^(&quot;|&#39;|"|')/.test(m)?'\x3cspan class="hl-s">'+m+'\x3c/span>':(/^(#|\/\/)/.test(m)?'\x3cspan class="hl-c">'+m+'\x3c/span>':(/^(True|False|None|true|false|null|undefined|\d)/.test(m)?'\x3cspan class="hl-n">'+m+'\x3c/span>':'\x3cspan class="hl-k">'+m+'\x3c/span>')));w.className='code-wrap';w.innerHTML='\x3cdiv class="code-hd">\x3cspan>'+lang+'\x3c/span>\x3cbutton type="button" class="c-btn cp">'+svgCopy+'\x3cspan>Copy\x3c/span>\x3c/button>\x3c/div>';pre.parentNode.insertBefore(w,pre);w.appendChild(pre);w.querySelector('.cp').onclick=function(){navigator.clipboard.writeText(pre.innerText);this.querySelector('span').textContent='Đã chép!';setTimeout(()=>this.querySelector('span').textContent='Copy',1500)}});
    }
    function omniNc(clear=true){
      if(clear){h=new Array();lastImg=null;sessionStorage.removeItem(K)}clearInterval(tw);tb.classList.remove('show');
      if(h.length){cw.innerHTML='';h.forEach(m=>{const d=document.createElement('div');d.className='m '+(m.role==='user'?'u':'b');m.role==='user'?d.textContent=m.content:renderBot(d,m.content,m.isFile);cw.appendChild(d)});renderMath(cw);scrollBot();return}
      cw.innerHTML='\x3cdiv id="omni-w" class="w">'+st+'\x3ch1 id="omni-q" style="min-height:1.3em">\x3c/h1>\x3cdiv class="chips">\x3cbutton class="chip">\x3c/button>\x3cbutton class="chip">\x3c/button>\x3cbutton class="chip">\x3c/button>\x3c/div>\x3c/div>';updateChips();cw.querySelectorAll('.chip').forEach(b=>b.onclick=()=>{ip.value=b.dataset.t;omniGo()});typeGreeting();
    }
    async function omniGo(){
      const raw=ip.value.trim();if((!raw&&!atFile)||sb.disabled)return;
      $('omni-w')?.remove();const curFile=atFile;ip.value='';sb.disabled=true;if(atFile){atFile=null;fi.value='';ft.style.display='none'}
      const u=document.createElement('div');u.className='m u';
      if(curFile?.img){u.innerHTML='\x3cimg src="'+curFile.img+'" style="max-width:220px;border-radius:10px;display:block;margin-bottom:'+(raw?'6px':'0')+'">';if(raw){const t=document.createElement('div');t.textContent=raw;u.appendChild(t)}}
      else u.textContent=curFile?'📄 [Đính kèm: '+curFile.name+']\n'+raw:raw;
      cw.appendChild(u);

      const isFile=!imgMode&&/(tạo|xuất|làm|lưu|soạn)\s*(ra\s*)?(file|tệp|pdf)/i.test(raw),bt=String.fromCharCode(96).repeat(3);
      let sendTxt=curFile?.text?(raw||'Hãy phân tích tệp này:')+'\n\n--- Nội dung tệp ('+curFile.name+') ---\n'+bt+'\n'+curFile.text+'\n'+bt:raw;
      if(isFile)sendTxt='BẮT BUỘC trả về ĐÚNG 3 phần ngăn cách bởi ===PDF_CONTENT=== (KHÔNG tự thêm lời chúc hay câu \'Tài liệu được tổng hợp\' ở cuối):\nTITLE: [Tên file không dấu]\n[3 gạch đầu dòng tóm tắt cực ngắn các ý chính]\n===PDF_CONTENT===\n[Nội dung đầy đủ dùng Markdown ## cho từng mục lớn]\n\nYêu cầu: '+sendTxt;
      const b=document.createElement('div');b.className='m b';b.innerHTML=imgMode?imgLd('Đang phác họa bức tranh...'):ld(isFile?'Đang tạo tệp PDF...':(curFile?.img?'Đang phân tích ảnh...':'Đang suy nghĩ...'));cw.appendChild(b);scrollBot(true);
      const pushImg=(im,en)=>{b.innerHTML='';b.appendChild(im);tb.classList.toggle('show',!isNearBot());try{const c=document.createElement('canvas');c.width=512;c.height=384;c.getContext('2d').drawImage(im,0,0,512,384);lastImg=c.toDataURL('image/jpeg',.8);h.push({role:'user',content:'[Tạo ảnh]: '+raw},{role:'assistant',content:'[Đã tạo ảnh: '+en+']'});sessionStorage.setItem(K,JSON.stringify(h))}catch(e){}};
      try{
        if(imgMode){
          const data=await(await fetch('/generate-image',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({prompt:raw})})).json();
          if(data.image_data){const im=new Image();im.className='gen-img';im.onload=()=>pushImg(im,data.en_prompt);im.src=data.image_data}
          else if(data.en_prompt){
            const q=encodeURIComponent(data.en_prompt),urls=new Array('https:'+sl+sl+'image.pollinations.ai'+sl+'prompt'+sl+q+'?width=1024&height=768&nologo=true&model=flux&seed='+Math.floor(Math.random()*999999),'https:'+sl+sl+'api.airforce'+sl+'imagine2?prompt='+q+'&model=flux');
            let i=0;const tryImg=()=>{if(i>=urls.length)return b.textContent='Các máy chủ tạo ảnh đang bận, bạn thử mô tả khác nhé!';const im=new Image();im.crossOrigin='anonymous';im.className='gen-img';im.onload=()=>pushImg(im,data.en_prompt);im.onerror=()=>{i++;tryImg()};im.src=urls[i]};tryImg();
          }else b.textContent=data.error||'Không tạo được ảnh.';
        }else{
          if(curFile)lastImg=null;
          const res=await fetch('/chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({msg:sendTxt,img:curFile?curFile.img:(lastImg||''),history:h})});
          const rd=res.body.getReader(),dc=new TextDecoder();let fl='',dirty=false,doneAll=false;
          const renderLoop=()=>{if(dirty&&!isFile){b.innerHTML=fmt(fl);tb.classList.toggle('show',!isNearBot());dirty=false}if(!doneAll)requestAnimationFrame(renderLoop)};
          requestAnimationFrame(renderLoop);
          while(true){const{done,value}=await rd.read();if(done){doneAll=true;break}fl+=dc.decode(value,{stream:true});dirty=true}
          fl+=dc.decode();renderBot(b,fl,isFile);renderMath(b);tb.classList.toggle('show',!isNearBot());
          h.push({role:'user',content:curFile?.img?'[Đã gửi ảnh: '+curFile.name+'] '+raw:raw},{role:'assistant',content:fl,isFile});sessionStorage.setItem(K,JSON.stringify(h));
        }
      }catch(e){b.textContent='Lỗi kết nối: '+e}finally{sb.disabled=false;ip.focus()}
    }
    function autoHoliday(){
      if(!window.confetti)return;
      const d=new Date(),m=d.getMonth()+1,day=d.getDate(),lun=new Intl.DateTimeFormat('en-u-ca-chinese',{month:'numeric',day:'numeric'}).format(d).split('/').map(Number),lm=lun[0],lday=lun[1];
      if((m===12&&day>=31)||(m===1&&day<=2)){confetti({particleCount:55,angle:60,spread:55,origin:{x:0,y:.7}});confetti({particleCount:55,angle:120,spread:55,origin:{x:1,y:.7}})}
      else if(lm===1&&lday<=5)confetti({particleCount:35,spread:100,origin:{y:0},colors:new Array('#f472b6','#fb7185','#facc15'),gravity:.45,scalar:.9});
      else if(m===12&&(day===24||day===25))confetti({particleCount:40,spread:120,origin:{y:0},colors:new Array('#ffffff','#e0f2fe'),gravity:.35,scalar:.8});
      else if(lm===8&&lday>=14&&lday<=16)confetti({particleCount:35,spread:90,origin:{y:.1},colors:new Array('#facc15','#fb923c'),shapes:new Array('star'),gravity:.5});
    }
    $('omni-nc').onclick=()=>omniNc(true);sb.onclick=omniGo;ip.onkeydown=e=>{if(e.key==='Enter')omniGo()};
    ip.onpaste=e=>{for(const it of(e.clipboardData||window.clipboardData).items)if(it.type.includes('image')){const dt=new DataTransfer();dt.items.add(it.getAsFile());fi.files=dt.files;fi.onchange();break}};
    window.onload=()=>{omniNc(false);setTimeout(autoHoliday,800)};
  </script>
</body>
</html>
