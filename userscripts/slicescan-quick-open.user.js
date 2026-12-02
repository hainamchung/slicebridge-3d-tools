// ==UserScript==
// @name         SliceScan — 1-Click Free AI 3D Model Inspector & .GLB -> 150mm .STL
// @name:de      SliceScan — 1-Klick AI 3D-Modell (.GLB -> 150mm .STL) kostenlos
// @name:es      SliceScan — Descargar Modelos 3D IA (.GLB -> .STL 150mm) Gratis en 1 Clic
// @name:pt-BR   SliceScan — Baixar Modelos 3D IA (.GLB -> .STL 150mm) Gratis em 1 Clique
// @name:fr      SliceScan — Inspecteur 3D IA & Export .GLB -> .STL 150mm en 1 Clic
// @name:it      SliceScan — Modelli 3D IA (.GLB -> .STL 150mm) Gratis in 1 Clic
// @name:ja      SliceScan — AI 3Dモデル無料確認＆.GLB→150mm .STLワンクリック変換
// @name:pl      SliceScan — Darmowy Podglad 3D AI i Eksport .GLB -> .STL 150mm
// @namespace    https://slicebridge.com/scan
// @version      1.0.0
// @description  Adds a lightweight floating "Open in SliceScan" button on public Meshy, Tripo3D, Hunyuan3D, Hi3D/Hitem3D, and Hyper3D Rodin showcase pages to inspect live 3D geometry, extract embedded 4K PBR textures, and export Z-up mm-scaled .STL/.OBJ files in your browser.
// @author       SliceBridge
// @license      MIT
// @match        https://www.meshy.ai/*
// @match        https://meshy.ai/*
// @match        https://studio.tripo3d.ai/*
// @match        https://www.tripo3d.ai/*
// @match        https://hy3d.tencent.ai/*
// @match        https://3d.hunyuan.tencent.com/*
// @match        https://www.hitem3d.ai/*
// @match        https://hitem3d.ai/*
// @match        https://hi3d.ai/*
// @match        https://www.hi3d.ai/*
// @match        https://hyper3d.ai/*
// @match        https://www.hyper3d.ai/*
// @homepageURL  https://slicebridge.com/scan
// @downloadURL  https://raw.githubusercontent.com/hainamchung/slicebridge-3d-tools/main/userscripts/slicescan-quick-open.user.js
// @updateURL    https://raw.githubusercontent.com/hainamchung/slicebridge-3d-tools/main/userscripts/slicescan-quick-open.user.js
// @grant        none
// ==/UserScript==

(function () {
  'use strict';
  if (document.getElementById('sb-slicescan-fab')) return;

  const btn = document.createElement('button');
  btn.id = 'sb-slicescan-fab';
  btn.type = 'button';
  btn.textContent = '⚡ Open in SliceScan (.GLB → .STL)';
  Object.assign(btn.style, {
    position: 'fixed',
    right: '18px',
    bottom: '18px',
    zIndex: '2147483640',
    padding: '10px 15px',
    borderRadius: '999px',
    border: '1px solid rgba(56, 189, 248, 0.65)',
    background: 'linear-gradient(135deg, #0b1220 0%, #111f38 100%)',
    color: '#e0f2fe',
    fontFamily: 'system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif',
    fontSize: '13px',
    fontWeight: '700',
    letterSpacing: '0.01em',
    boxShadow: '0 8px 24px rgba(0, 0, 0, 0.42)',
    cursor: 'pointer',
    transition: 'transform 0.15s ease, box-shadow 0.15s ease',
  });

  btn.addEventListener('mouseenter', () => {
    btn.style.transform = 'translateY(-2px)';
    btn.style.boxShadow = '0 12px 28px rgba(56, 189, 248, 0.35)';
  });
  btn.addEventListener('mouseleave', () => {
    btn.style.transform = 'translateY(0)';
    btn.style.boxShadow = '0 8px 24px rgba(0, 0, 0, 0.42)';
  });
  btn.addEventListener('click', () => {
    const target = 'https://slicebridge.com/scan?src=userscript&url=' + encodeURIComponent(window.location.href);
    window.open(target, '_blank', 'noopener,noreferrer');
  });

  document.body.appendChild(btn);
})();
