import {test} from 'node:test';
import assert from 'node:assert/strict';
import {inviteCode,invitationLinks,renderInvitation} from '../lib/invite-page.js';
test('only bounded invite tokens are accepted',()=>{for(const x of ['','https://evil.test',null,'A'.repeat(13),'../../etc'])assert.equal(inviteCode(x),null);assert.equal(inviteCode('abcdef123456'),'ABCDEF123456')});
test('same invitation survives web and OneLink hops',()=>{const x=invitationLinks('abcdef123456'),u=new URL(x.download);assert.equal(u.hostname,'hoopcut.onelink.me');assert.equal(u.searchParams.get('deep_link_sub1'),'ABCDEF123456');assert.equal(u.searchParams.get('af_dp'),x.open);assert.equal(u.searchParams.get('af_web_dp'),x.canonical)});
test('metadata and visible inviter are escaped, cover is absolute',()=>{const html=renderInvitation({code:'ABCDEF123456',name:'<script>"evil</script>'});assert.ok(!html.includes('<script>'));assert.ok(html.includes('&lt;script&gt;'));assert.ok(html.includes('https://hoopcut.ai/assets/invite/share-gift-v2.png'));assert.ok(html.includes('name="twitter:card" content="summary"'))});
