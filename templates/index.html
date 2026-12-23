<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Omni Assistant</title>
  <link rel="icon" type="image/svg+xml" href="data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI+PGRlZnM+PGxpbmVhckdyYWRpZW50IGlkPSJnIiB4MT0iMCUiIHkxPSIwJSIgeDI9IjEwMCUiIHkyPSIxMDAlIj48c3RvcCBvZmZzZXQ9IjAlIiBzdG9wLWNvbG9yPSIjNjBhNWZhIi8+PHN0b3Agb2Zmc2V0PSI1MCUiIHN0b3AtY29sb3I9IiNlODc5ZjkiLz48c3RvcCBvZmZzZXQ9IjEwMCUiIHN0b3AtY29sb3I9IiNmNDcyYjYiLz48L2xpbmVhckdyYWRpZW50PjwvZGVmcz48cGF0aCBmaWxsPSJ1cmwoI2cpIiBkPSJNMTIgMUMxMi43IDcuOCAxNi4yIDExLjMgMjMgMTJDMTYuMiAxMi43IDEyLjcgMTYuMiAxMiAyM0MxMS4zIDE2LjIgNy44IDEyLjcgMSAxMkM3LjggMTEuMyAxMS4zIDcuOCAxMiAxWiIvPjwvc3ZnPg==">
  <script>
    window.MathJax={tex:{inlineMath:[['$','$'],['\\(','\\)']],displayMath:[['$$','$$'],['\\[','\\]']]}};
    const base="https://cdn."+"jsdelivr.net/npm/";
    ['marked/marked.min.js','mathjax@3/es5/tex-mml-chtml.js','pdfjs-dist@3.11.174/build/pdf.min.js','mammoth@1.6.0/mammoth.browser.min.js','xlsx@0.18.5/dist/xlsx.full.min.js','jszip@3.10.1/dist/jszip.min.js'].forEach(p=>{
      const s=document.createElement('script');
      s.src=base+p;
      document.head.appendChild(s);
    });
  </script>
  <style>
    *{box-sizing:border-box;margin:0;padding:0;font-family:system-ui,-apple-system,sans-serif}
    body{position:relative;background:linear-gradient(135deg,#09122c 0%,#1e3a8a 42%,#701a75 78%,#500724 100%);color:#f8fafc;height:100dvh;display:flex;flex-direction:column;overflow:hidden}
    body::before,body::after{content:"";position:fixed;inset:0;pointer-events:none;z-index:0}
    body::before{background:radial-gradient(circle 1.5px at 8% 14%,rgba(255,255,255,.9) 50%,transparent 100%),radial-gradient(circle 2px at 23% 11%,rgba(255,255,255,.95) 50%,transparent 100%),radial-gradient(circle 1.5px at 12% 42%,rgba(255,255,255,.75) 50%,transparent 100%),radial-gradient(circle 1.5px at 45% 26%,rgba(255,255,255,.65) 50%,transparent 100%),radial-gradient(circle 2px at 6% 33%,rgba(196,181,253,.85) 50%,transparent 100%);animation:twinkle 3.5s ease-in-out infinite alternate}
    body::after{background:radial-gradient(circle 1.2px at 15% 28%,rgba(147,197,253,.85) 50%,transparent 100%),radial-gradient(circle 1.5px at 31% 22%,rgba(240,171,252,.8) 50%,transparent 100%),radial-gradient(circle 1.2px at 38% 15%,rgba(147,197,253,.9) 50%,transparent 100%),radial-gradient(circle 1.2px at 19% 52%,rgba(255,255,255,.65) 50%,transparent 100%),radial-gradient(circle 1.5px at 52% 12%,rgba(255,255,255,.7) 50%,transparent 100%);animation:twinkle 2.5s ease-in-out infinite alternate-reverse}
    .hd,#omni-box,.in-w{position:relative;z-index:1}
    @keyframes twinkle{0%{opacity:.25}100%{opacity:1}}
    .hd{padding:14px 24px;background:rgba(15,23,42,.45);backdrop-filter:blur(14px);border-bottom:1px solid rgba(236,72,153,.28);display:flex;justify-content:space-between;align-items:center}
    .hd h2{font-size:18px;background:linear-gradient(90deg,#60a5fa,#e879f9,#f472b6);-webkit-background-clip:text;-webkit-text-fill-color:transparent}
    .hd small{font-size:11px;background:rgba(236,72,153,.2);color:#fbcfe8;padding:2px 8px;border-radius:10px;border:1px solid rgba(244,114,182,.5);-webkit-text-fill-color:#fbcfe8}
    .btn-n{background:rgba(15,23,42,.5);border:1px solid rgba(96,165,250,.45);color:#f1f5f9;padding:7px 14px;border-radius:10px;cursor:pointer;font-size:13px;transition:.2s}
    .btn-n:hover{border-color:#f472b6;background:rgba(236,72,153,.25);color:#fff}
    #omni-box{flex:1;overflow-y:auto;padding:20px 16px;display:flex;flex-direction:column}
    .cw{width:100%;max-width:1100px;margin:0 auto;display:flex;flex-direction:column;gap:16px;flex:1}
    .w{margin:auto;text-align:center;display:flex;flex-direction:column;align-items:center;gap:16px}
    .st-box{position:relative;width:68px;height:68px;display:flex;align-items:center;justify-content:center}
    .w-ring{position:absolute;inset:0;width:100%;height:100%;animation:ringIntro 1.35s cubic-bezier(.22,1,.36,1) 1 forwards}
    .w-st{width:44px;height:44px;filter:drop-shadow(0 0 18px rgba(236,72,153,.8));animation:starIntro 1.3s cubic-bezier(.22,1,.36,1) 1 forwards}
    @keyframes starIntro{0%{transform:scale(1)}25%{transform:scale(1.4);filter:drop-shadow(0 0 28px rgba(236,72,153,1))}65%{transform:scale(1.4);filter:drop-shadow(0 0 28px rgba(236,72,153,1))}100%{transform:scale(1);filter:drop-shadow(0 0 18px rgba(236,72,153,.8))}}
    @keyframes ringIntro{0%{transform:scale(.4) rotate(0deg);opacity:0}25%{transform:scale(1.25) rotate(130deg);opacity:1}65%{transform:scale(1.25) rotate(280deg);opacity:1}100%{transform:scale(.2) rotate(360deg);opacity:0}}
    .w h1{font-size:26px;background:linear-gradient(90deg,#93c5fd,#f0abfc,#f9a8d4);-webkit-background-clip:text;-webkit-text-fill-color:transparent}
    .chips{display:flex;flex-wrap:wrap;justify-content:center;gap:8px}
    .chip{background:rgba(15,23,42,.5);backdrop-filter:blur(10px);border:1px solid rgba(244,114,182,.35);color:#f1f5f9;padding:9px 15px;border-radius:20px;font-size:13.5px;cursor:pointer;transition:.2s}
    .chip:hover{border-color:#60a5fa;background:rgba(59,130,246,.3);color:#fff}
    .m{max-width:85%;padding:14px 18px;border-radius:16px;line-height:1.68;font-size:15px}
    .u{align-self:flex-end;background:linear-gradient(135deg,#2563eb,#db2777);color:#fff;white-space:pre-wrap;box-shadow:0 4px 18px rgba(219,39,119,.35)}
    .b{align-self:flex-start;background:rgba(15,23,42,.55);backdrop-filter:blur(14px);border:1px solid rgba(244,114,182,.3);width:100%;box-shadow:0 4px 20px rgba(0,0,0,.25)}
    .b h1,.b h2,.b h3{margin:12px 0 6px;color:#7dd3fc}
    .b strong{color:#fbcfe8}
    .b ul,.b ol{margin-left:20px;margin-bottom:8px}
    .b p{margin-bottom:8px}
    .b hr{border:none;border-top:1px solid rgba(244,114,182,.3);margin:12px 0}
    .b table{border-collapse:collapse;width:100%;margin:8px 0;font-size:14px}
    .b th,.b td{border:1px solid rgba(244,114,182,.35);padding:6px 10px}
    .b th{background:rgba(15,23,42,.75);color:#f9a8d4}
    pre{background:rgba(9,13,22,.8);padding:10px;border-radius:8px;overflow-x:auto;margin:8px 0;font-family:monospace;font-size:13.5px;border:1px solid rgba(96,165,250,.35)}
    code{background:rgba(255,255,255,.12);padding:2px 5px;border-radius:4px;font-family:monospace}
    .ld{display:inline-flex;align-items:center;gap:10px;color:#e2e8f0}
    .orb{position:relative;width:28px;height:28px;display:flex;align-items:center;justify-content:center}
    .cm{position:absolute;inset:0;animation:sp 1.2s linear infinite}
    .st{width:14px;height:14px;animation:pl 1.8s ease-in-out infinite}
    @keyframes pl{0%,100%{transform:scale(.9);filter:drop-shadow(0 0 4px rgba(96,165,250,.7))}50%{transform:scale(1.15);filter:drop-shadow(0 0 10px rgba(236,72,153,.95))}}
    @keyframes sp{to{transform:rotate(360deg)}}
    .in-w{padding:12px 16px 18px;background:transparent}
    .in{max-width:1100px;margin:0 auto;background:rgba(30,41,59,.72);backdrop-filter:blur(18px);border:1.5px solid rgba(244,114,182,.65);border-radius:26px;padding:6px 8px 6px 10px;display:flex;gap:8px;align-items:center;box-shadow:0 8px 32px rgba(0,0,0,.4),0 0 18px rgba(236,72,153,.25);transition:.25s}
    .in:focus-within{background:rgba(30,41,59,.88);border-color:#60a5fa;box-shadow:0 8px 32px rgba(0,0,0,.45),0 0 24px rgba(96,165,250,.45);transform:translateY(-1px)}
    .at-b{width:38px;height:38px;border-radius:50%;background:rgba(15,23,42,.65);border:1px solid rgba(148,163,184,.35);color:#cbd5e1;cursor:pointer;display:flex;align-items:center;justify-content:center;flex-shrink:0;transition:.2s}
    .at-b:hover{border-color:#f472b6;color:#fff;background:rgba(236,72,153,.2)}
    .at-b.active{border-color:#f472b6;background:linear-gradient(135deg,rgba(59,130,246,.45),rgba(236,72,153,.45));color:#fff;box-shadow:0 0 14px rgba(236,72,153,.55)}
    .f-tag{max-width:1100px;margin:0 auto 8px;display:none}
    .f-pill{display:inline-flex;align-items:center;gap:8px;background:rgba(30,41,59,.85);border:1px solid rgba(244,114,182,.55);color:#fbcfe8;padding:5px 12px;border-radius:14px;font-size:13px}
    .f-pill button{background:none;border:none;color:#f472b6;cursor:pointer;font-weight:bold;font-size:15px}
    input{flex:1;background:transparent;border:none;color:#fff;font-size:15px;outline:none;padding:8px 0}
    input::placeholder{color:#cbd5e1}
    .sb{width:40px;height:40px;border-radius:50%;background:linear-gradient(135deg,#3b82f6,#ec4899);color:#fff;border:1px solid rgba(255,255,255,.3);cursor:pointer;display:flex;align-items:center;justify-content:center;box-shadow:0 0 14px rgba(236,72,153,.5);transition:.2s;flex-shrink:0}
    .sb:hover:not(:disabled){transform:scale(1.06);box-shadow:0 0 20px rgba(96,165,250,.7)}
    .sb:disabled{opacity:.45;cursor:not-allowed}
    @media (max-width: 640px) {
      .hd { padding: 10px 14px; }
      .hd h2 { font-size: 16px; }
      .btn-n { padding: 6px 10px; font-size: 12px; }
      #omni-box { padding: 14px 10px; }
      .m { max-width: 94%; padding: 11px 14px; font-size: 14.5px; }
      .w h1 { font-size: 21px; padding: 0 10px; }
      .chip { font-size: 12.5px; padding: 7px 12px; }
      .in-w { padding: 8px 10px 12px; }
      .in { padding: 5px 6px 5px 8px; gap: 4px; }
      .at-b { width: 32px; height: 32px; }
      .sb { width: 36px; height: 36px; }
      input { font-size: 16px; }
    }
  </style>
</head>
<body>
  <div class="hd">
    <h2>✦ Omni Assistant <small>Alpha</small></h2>
    <button class="btn-n" id="omni-nc">+ Cuộc trò chuyện mới</button>
  </div>
  <div id="omni-box"><div class="cw" id="cw"></div></div>
  <div class="in-w">
    <div id="f-tag" class="f-tag"><span class="f-pill"><span id="f-name"></span><button type="button" id="f-rm">×</button></span></div>
    <div class="in">
      <input type="file" id="omni-f" hidden accept="image/*,.pdf,.docx,.xlsx,.xls,.pptx,.txt,.py,.html,.css,.js,.json,.md,.csv">
      <input type="file" id="omni-c" hidden accept="image/*" capture="environment">
      <button type="button" id="omni-ab" class="at-b" title="Đính kèm ảnh / tài liệu"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21.44 11.05l-9.19 9.19a6 6 0 0 1-8.49-8.49l9.19-9.19a4 4 0 0 1 5.66 5.66l-9.2 9.19a2 2 0 0 1-2.83-2.83l8.49-8.48"/></svg></button>
      <button type="button" id="omni-cb" class="at-b" title="Chụp ảnh trực tiếp"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M23 19a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4l2-3h6l2 3h4a2 2 0 0 1 2 2z"/><circle cx="12" cy="13" r="4"/></svg></button>
      <button type="button" id="omni-ib" class="at-b" title="Chế độ tạo ảnh AI"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="3" ry="3"/><circle cx="8.5" cy="8.5" r="1.5"/><polyline points="21 15 16 10 5 21"/></svg></button>
      <input id="omni-p" placeholder="Hỏi bất cứ điều gì..." autocomplete="off">
      <button id="omni-sb" class="sb"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><line x1="22" y1="2" x2="11" y2="13"/><polygon points="22 2 15 22 11 13 2 9 22 2"/></svg></button>
    </div>
  </div>
  <script>
    const K='omni_lite_chat';
    let h=JSON.parse(sessionStorage.getItem(K)||'[]'),tw,atFile=null,imgMode=false,lastImg=null;
    const bx=document.getElementById('omni-box'),cw=document.getElementById('cw'),ip=document.getElementById('omni-p'),sb=document.getElementById('omni-sb');
    const fi=document.getElementById('omni-f'),fc=document.getElementById('omni-c'),ft=document.getElementById('f-tag'),fn=document.getElementById('f-name'),ib=document.getElementById('omni-ib');
    const qs=['Xin chào, tôi có thể giúp gì cho bạn?','Chúng ta nên bắt đầu từ đâu nhỉ?','Hôm nay bạn đang tò mò về điều gì?','Bạn đang muốn khám phá ý tưởng gì nào?'];
    const st='<div class="st-box"><svg class="w-ring" viewBox="0 0 68 68"><defs><linearGradient id="rg" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#60a5fa"/><stop offset="50%" stop-color="#e879f9"/><stop offset="100%" stop-color="#f472b6"/></linearGradient></defs><circle cx="34" cy="34" r="30" fill="none" stroke="url(#rg)" stroke-width="2" stroke-linecap="round" stroke-dasharray="110 78"/></svg><svg class="w-st" viewBox="0 0 24 24"><defs><linearGradient id="sg" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#60a5fa"/><stop offset="50%" stop-color="#e879f9"/><stop offset="100%" stop-color="#f472b6"/></linearGradient></defs><path fill="url(#sg)" d="M12 1C12.7 7.8 16.2 11.3 23 12C16.2 12.7 12.7 16.2 12 23C11.3 16.2 7.8 12.7 1 12C7.8 11.3 11.3 7.8 12 1Z"/></svg></div>';
    const ld=t=>'<div class="ld"><div class="orb"><svg class="cm" viewBox="0 0 36 36"><defs><linearGradient id="lg" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#60a5fa"/><stop offset="50%" stop-color="#e879f9"/><stop offset="100%" stop-color="#f472b6"/></linearGradient></defs><circle cx="18" cy="18" r="14" fill="none" stroke="url(#lg)" stroke-width="2.5" stroke-dasharray="44 44"/></svg><svg class="st" viewBox="0 0 24 24"><path fill="url(#lg)" d="M12 1C12.7 7.8 16.2 11.3 23 12C16.2 12.7 12.7 16.2 12 23C11.3 16.2 7.8 12.7 1 12C7.8 11.3 11.3 7.8 12 1Z"/></svg></div><span>'+t+'</span></div>';

    ib.onclick=()=>{
      imgMode=!imgMode;
      ib.classList.toggle('active',imgMode);
      ip.placeholder=imgMode?'Mô tả bức ảnh bạn muốn AI tạo...':'Hỏi bất cứ điều gì...';
      ip.focus();
    };

    function warnTooLong(name){
      ft.style.display='none';fi.value='';atFile=null;
      const w=document.getElementById('omni-w');if(w)w.remove();
      const u=document.createElement('div');u.className='m u';u.textContent='📄 [Đính kèm: '+name+']';cw.appendChild(u);
      const b=document.createElement('div');b.className='m b';
      b.textContent='Xin lỗi, tệp này có nội dung quá dài nên nằm ngoài khả năng xử lý hiện tại của tôi. Bạn vui lòng chọn tệp ngắn hơn hoặc cắt nhỏ nội dung nhé!';
      cw.appendChild(b);bx.scrollTop=bx.scrollHeight;
    }

    document.getElementById('omni-ab').onclick=()=>fi.click();
    document.getElementById('omni-cb').onclick=()=>fc.click();
    fc.onchange=()=>{if(fc.files[0]){const dt=new DataTransfer();dt.items.add(fc.files[0]);fi.files=dt.files;fi.onchange();fc.value='';}};

    fi.onchange=async()=>{
      const f=fi.files[0];if(!f)return;
      fn.textContent='⏳ Đang xử lý '+f.name+'...';ft.style.display='block';
      try{
        let nm=f.name.toLowerCase(),txt='';
        if(/\.(png|jpe?g|webp)$/.test(nm)){
          const url=URL.createObjectURL(f),im=new Image();
          await new Promise((res,rej)=>{im.onload=res;im.onerror=rej;im.src=url;});
          const max=1024,sc=Math.min(1,max/Math.max(im.width,im.height)),cv=document.createElement('canvas');
          cv.width=im.width*sc;cv.height=im.height*sc;
          cv.getContext('2d').drawImage(im,0,0,cv.width,cv.height);
          URL.revokeObjectURL(url);
          atFile={name:f.name,img:cv.toDataURL('image/jpeg',0.85)};
          fn.textContent='🖼️ '+f.name;ip.focus();return;
        }else if(nm.endsWith('.pdf')){
          pdfjsLib.GlobalWorkerOptions.workerSrc=base+'pdfjs-dist@3.11.174/build/pdf.worker.min.js';
          const pdf=await pdfjsLib.getDocument(await f.arrayBuffer()).promise;
          for(let i=1;i<=pdf.numPages;i++){
            const p=await pdf.getPage(i),c=await p.getTextContent();
            txt+=c.items.map(s=>s.str).join(' ')+'\n';
            if(txt.length>100000) return warnTooLong(f.name);
          }
        }else if(nm.endsWith('.docx')){
          txt=(await mammoth.extractRawText({arrayBuffer:await f.arrayBuffer()})).value;
        }else if(/\.(xlsx|xls)$/.test(nm)){
          const wb=XLSX.read(await f.arrayBuffer(),{type:'array'});
          wb.SheetNames.forEach(s=>{txt+=`--- Sheet: ${s} ---\n`+XLSX.utils.sheet_to_csv(wb.Sheets[s])+'\n';});
        }else if(nm.endsWith('.pptx')){
          const zip=await JSZip.loadAsync(await f.arrayBuffer());
          const slides=Object.keys(zip.files).filter(k=>/^ppt\/slides\/slide\d+\.xml$/.test(k)).sort((a,b)=>a.match(/\d+/)[0]-b.match(/\d+/)[0]);
          for(const s of slides){
            const xml=await zip.files[s].async('text');
            const doc=new DOMParser().parseFromString(xml,'text/xml');
            txt+=`[Slide ${s.match(/\d+/)[0]}]: `+Array.from(doc.getElementsByTagName('a:t')).map(t=>t.textContent).join(' ')+'\n';
          }
        }else{
          txt=await f.text();
        }
        if(txt.length>100000) return warnTooLong(f.name);
        atFile={name:f.name,text:txt};
        fn.textContent='📄 '+f.name;ip.focus();
      }catch(e){ft.style.display='none';alert('Lỗi đọc tệp: '+e);}
    };
    document.getElementById('f-rm').onclick=()=>{atFile=null;fi.value='';ft.style.display='none';};
    function fmt(s){
      let c=s.replace(/<end_of_turn>/g,'').replace(/!\[.*?\]\(.*?\)/g,'').replace(/【.*?】/g,''),mb=[];
      c=c.replace(/(\$\$[\s\S]*?\$\$|\\\[[\s\S]*?\\\]|\\\([\s\S]*?\\\)|\$[^\$\n]+?\$)/g,m=>{mb.push(m);return 'MATHBLOCK'+(mb.length-1)+'ENDMATH';});
      return (window.marked?marked.parse(c):c.replace(/\n/g,'<br>')).replace(/MATHBLOCK(\d+)ENDMATH/g,(_,i)=>mb[i]);
    }

    function omniNc(clear=true){
      if(clear){h=[];lastImg=null;sessionStorage.removeItem(K);}
      clearInterval(tw);
      if(h.length){
        cw.innerHTML='';
        h.forEach(m=>{const d=document.createElement('div');d.className='m '+(m.role==='user'?'u':'b');m.role==='user'?d.textContent=m.content:d.innerHTML=fmt(m.content);cw.appendChild(d);});
        if(window.MathJax&&MathJax.typesetPromise)MathJax.typesetPromise([cw]).catch(()=>{});
        bx.scrollTop=bx.scrollHeight;return;
      }
      const q=qs[Math.floor(Math.random()*qs.length)];
      cw.innerHTML='<div id="omni-w" class="w">'+st+'<h1 id="omni-q" style="min-height:1.3em"></h1><div class="chips"><button class="chip" data-t="Ôn lại 7 hằng đẳng thức đáng nhớ">Gợi nhắc kiến thức</button><button class="chip" data-t="Gợi ý 5 ý tưởng quà tặng sinh nhật độc đáo">Lên ý tưởng</button><button class="chip" data-t="Tại sao bầu trời lại có màu xanh nhỉ?">Khám phá khoa học</button></div></div>';
      cw.querySelectorAll('.chip').forEach(b=>b.onclick=()=>{ip.value=b.getAttribute('data-t');omniGo();});
      const el=document.getElementById('omni-q');let i=0;
      tw=setInterval(()=>{if(!el||i>=q.length)return clearInterval(tw);el.textContent+=q[i++];},32);
    }

    async function omniGo(){
      const raw=ip.value.trim();if((!raw&&!atFile)||sb.disabled)return;
      const w=document.getElementById('omni-w');if(w)w.remove();
      const curFile=atFile;
      ip.value='';sb.disabled=true;
      if(atFile){atFile=null;fi.value='';ft.style.display='none';}

      const u=document.createElement('div');u.className='m u';
      if(curFile&&curFile.img){
        u.innerHTML=`<img src="${curFile.img}" style="max-width:220px;border-radius:10px;display:block;margin-bottom:${raw?'6px':'0'}">`+(raw?`<div>${raw}</div>`:'');
      }else{
        u.textContent=curFile?`📄 [Đính kèm: ${curFile.name}]\n${raw}`:raw;
      }
      cw.appendChild(u);

      const sendTxt=(curFile&&curFile.text)?`${raw||'Hãy phân tích tệp này:'}\n\n--- Nội dung tệp (${curFile.name}) ---\n\`\`\`\n${curFile.text}\n\`\`\``:raw;
      const b=document.createElement('div');b.className='m b';
      b.innerHTML=ld(imgMode?'Đang tạo ảnh bằng AI...':(curFile&&curFile.img?'Đang xem ảnh...':'Đang suy nghĩ...'));
      cw.appendChild(b);
      bx.scrollTop=bx.scrollHeight;

      try{
        if(imgMode){
          const res=await fetch('/generate-image',{
            method:'POST',
            headers:{'Content-Type':'application/json'},
            body:JSON.stringify({prompt:raw})
          });
          const data=await res.json();
          if(data.en_prompt){
            const s=String.fromCharCode(47),q=encodeURIComponent(data.en_prompt),sd=Math.floor(Math.random()*999999);
            const urls=[
              'https:'+s+s+'image.pollinations.ai'+s+'prompt'+s+q+'?width=1024&height=768&nologo=true&model=flux&seed='+sd,
              'https:'+s+s+'image.pollinations.ai'+s+'prompt'+s+q+'?width=1024&height=768&nologo=true&model=turbo&seed='+sd,
              'https:'+s+s+'api.airforce'+s+'imagine2?prompt='+q+'&model=flux'
            ];
            let i=0;
            const tryImg=()=>{
              if(i>=urls.length){b.textContent='Các máy chủ tạo ảnh đang bận, bạn thử mô tả khác nhé!';return;}
              const im=new Image();
              im.crossOrigin='anonymous';
              im.style='max-width:100%;border-radius:12px;display:block;box-shadow:0 4px 16px rgba(0,0,0,.35)';
              im.onload=()=>{
                if(i<2 && im.naturalWidth===im.naturalHeight){i++;tryImg();return;}
                b.innerHTML='';b.appendChild(im);bx.scrollTop=bx.scrollHeight;
                try{
                  const c=document.createElement('canvas');c.width=512;c.height=384;
                  c.getContext('2d').drawImage(im,0,0,512,384);
                  lastImg=c.toDataURL('image/jpeg',0.8);
                  h.push({role:'user',content:'[Tạo ảnh]: '+raw},{role:'assistant',content:'[Đã tạo ảnh: '+data.en_prompt+']'});
                  sessionStorage.setItem(K,JSON.stringify(h));
                }catch(e){}
              };
              im.onerror=()=>{i++;tryImg();};
              im.src=urls[i];
            };
            tryImg();
          }else{
            b.textContent=data.error||'Không tạo được ảnh.';
          }
        }else{
          if(curFile)lastImg=null;
          const res=await fetch('/chat',{
            method:'POST',
            headers:{'Content-Type':'application/json'},
            body:JSON.stringify({msg:sendTxt,img:curFile?curFile.img:(lastImg||''),history:h})
          });
          const rd=res.body.getReader(),dc=new TextDecoder();let fl='',f1=true;
          while(true){
            const{done,value}=await rd.read();if(done)break;
            if(f1){b.textContent='';f1=false;}
            fl+=dc.decode(value,{stream:true});b.innerHTML=fmt(fl);bx.scrollTop=bx.scrollHeight;
          }
          fl+=dc.decode();
          b.innerHTML=fmt(fl);
          if(window.MathJax&&MathJax.typesetPromise)MathJax.typesetPromise([b]).catch(()=>{});
          const histUser=curFile&&curFile.img?`[Đã gửi ảnh: ${curFile.name}] ${raw}`:sendTxt;
          h.push({role:'user',content:histUser},{role:'assistant',content:fl});
          sessionStorage.setItem(K,JSON.stringify(h));
        }
      }catch(e){b.textContent='Lỗi kết nối: '+e;}
      finally{sb.disabled=false;ip.focus();}
    }

    document.getElementById('omni-nc').onclick=()=>omniNc(true);
    sb.onclick=omniGo;
    ip.onkeydown=e=>{if(e.key==='Enter')omniGo();};
    ip.onpaste=e=>{
      const items=(e.clipboardData||window.clipboardData).items;
      for(const it of items){
        if(it.type.indexOf('image')!==-1){
          const file=it.getAsFile();
          const dt=new DataTransfer();dt.items.add(file);
          fi.files=dt.files;fi.onchange();
          break;
        }
      }
    };
    window.onload=()=>omniNc(false);
  </script>
</body>
</html>
