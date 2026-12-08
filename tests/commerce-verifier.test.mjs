import test from 'node:test';import assert from 'node:assert/strict';
import {X509Certificate} from 'node:crypto';import {readFileSync} from 'node:fs';
import handler from '../lib/commerce-verifier.js';
process.env.HC_COMMERCE_VERIFIER_SANDBOX='test-only-'+('s'.repeat(48));
async function call(body,secret=process.env.HC_COMMERCE_VERIFIER_SANDBOX,method='POST'){
 let result;const res={setHeader(){},statusCode:0,end(s){result={status:this.statusCode,body:JSON.parse(s)}}};
 await handler({method,body,headers:{'x-hc-commerce-verifier':secret}},res);return result;
}
const b={environment:'Sandbox',kind:'transaction',jws:'not-an-apple-jws'};
test('wrong server credential rejected',async()=>assert.equal((await call(b,'wrong')).status,401));
test('public GET rejected',async()=>assert.equal((await call(b,undefined,'GET')).status,405));
test('Production cannot borrow Sandbox secret',async()=>assert.equal((await call({...b,environment:'Production'})).status,401));
test('unknown environment rejected',async()=>assert.equal((await call({...b,environment:'Xcode'})).status,400));
test('oversized body rejected',async()=>assert.equal((await call({...b,jws:'x'.repeat(100001)})).status,400));
test('all verifier types reject fake signed data',async()=>{for(const kind of ['transaction','notification','renewal']){const r=await call({...b,kind});assert.equal(r.status,400);assert.equal(r.body.error,'invalid_apple_signature')}});
test('Node implements certificate publicKey, verify and key export',()=>{
 const s=readFileSync(new URL('../lib/commerce-verifier.js',import.meta.url),'utf8');const base=s.match(/const ROOT_BASE64='([^']+)'/)[1];const cert=new X509Certificate(Buffer.from(base,'base64'));
 assert.equal(cert.ca,true);assert.equal(cert.verify(cert.publicKey),true);assert.match(cert.publicKey.export({type:'spki',format:'pem'}),/BEGIN PUBLIC KEY/);
});
