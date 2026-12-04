const ORIGIN = 'https://hoopcut.ai';
export function inviteCode(value) {
  return typeof value === 'string' && /^[a-f0-9]{12}$/i.test(value) ? value.toUpperCase() : null;
}
const escape = value => String(value).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
export function invitationLinks(rawCode) {
  const code = inviteCode(rawCode);
  if (!code) throw new Error('Invalid invitation');
  const canonical = `${ORIGIN}/invite/${code}`;
  const open = `hoopcut://invite?code=${code}`;
  const download = new URL('https://hoopcut.onelink.me/SDN0');
  Object.entries({pid:'af_app_invites',c:'invite',deep_link_value:'invite',deep_link_sub1:code,af_dp:open,af_web_dp:canonical}).forEach(([k,v])=>download.searchParams.set(k,v));
  return {canonical,open,download:download.href};
}
export function renderInvitation({code,name}) {
  const links = invitationLinks(code);
  const inviter = escape((name || 'Your friend').slice(0,60));
  const title = `${inviter} invited you to HoopCut.`;
  return `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><title>${title}</title><meta name="robots" content="noindex"><link rel="canonical" href="${links.canonical}"><meta property="og:type" content="website"><meta property="og:title" content="HoopCut · Invite friends"><meta property="og:description" content="Turn your basketball games into highlights worth sharing."><meta property="og:url" content="${links.canonical}"><meta property="og:image" content="${ORIGIN}/assets/invite/share-gift-v2.png"><meta property="og:image:width" content="512"><meta property="og:image:height" content="512"><meta property="og:image:alt" content="HoopCut invitation gift"><link rel="apple-touch-icon" href="/assets/invite/share-gift-v2.png"><meta name="twitter:card" content="summary"><style>
*{box-sizing:border-box}body{margin:0;background:#0c0d0b;color:#f6f1e7;font-family:-apple-system,BlinkMacSystemFont,sans-serif}main{position:relative;isolation:isolate;max-width:560px;min-height:100svh;margin:auto;padding:calc(28px + env(safe-area-inset-top)) 24px calc(32px + env(safe-area-inset-bottom));display:flex;flex-direction:column}.hero,.fade{position:absolute;inset:0;width:100%;height:100%;z-index:-2}.hero{object-fit:cover;object-position:center top}.fade{z-index:-1;background:linear-gradient(180deg,rgba(16,18,21,.44),rgba(21,21,21,.13) 10%,rgba(18,17,17,.04) 23%,rgba(16,13,11,.25) 34%,rgba(16,13,11,.62) 44%,rgba(12,13,11,.91) 59%,rgba(12,13,11,.99) 78%,#0c0d0b)}.brand{width:102px;height:43px;object-fit:contain}.content{margin-top:auto;padding-top:44svh}h1{font-size:clamp(30px,8.64vw,38px);line-height:1.13;letter-spacing:-.75px;margin:0 0 20px;overflow-wrap:anywhere}p{font-size:18px;line-height:25px;color:#b9b1a5;margin:0 0 28px}.download{display:flex;align-items:center;justify-content:center;gap:9px;background:linear-gradient(90deg,#ffc28f,#ff9652);border-radius:29px;min-height:58px;color:#211309;font-size:17px;font-weight:600;text-decoration:none;padding:12px}.download img{width:20px;height:20px}.hint{font-size:14px;line-height:20px;text-align:center;margin:20px 0 12px}.open{display:block;text-align:center;color:#ffc28f;font-size:14px;padding:12px;min-height:44px}a:focus-visible{outline:3px solid white;outline-offset:4px}@media(min-width:700px){main{min-height:900px}}
</style></head><body><main><img class="hero" src="/assets/invite/hero.webp" alt="" fetchpriority="high"><div class="fade"></div><img class="brand" src="/assets/invite/wordmark.svg" alt="HoopCut"><section class="content"><h1>${inviter} invited you<br>to HoopCut.</h1><p>Turn your basketball games into<br>highlights worth sharing.</p><a class="download" href="${escape(links.download)}"><img src="/assets/invite/apple.svg" alt="">Download on the App Store</a><p class="hint">Sign up in the app to accept the invite.</p><a class="open" href="${escape(links.open)}">Already have HoopCut? Open app</a></section></main><script src="/assets/invite/invite.js" defer></script></body></html>`;
}
