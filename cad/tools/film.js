// node film.js KATALOG THREE_DIR OD DO KROK [png]  -> KATALOG/k/00001.jpg ; render w Chromium (playwright)
const {chromium}=require('playwright'),fs=require('fs'),http=require('http'),path=require('path');
const [,,kat,three,od,do_,krok]=process.argv;
const html=`<body style="margin:0"><script type="importmap">{"imports":{"three":"/three/three.module.js"}}</script><script type="module">
import * as T from 'three';
const W=1280,H=720,R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(W,H);R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;R.shadowMap.autoUpdate=false;
const S=new T.Scene();S.background=new T.Color('#e9edf0');S.add(new T.HemisphereLight('#ffffff','#9aa0a6',1.7));
const L=new T.DirectionalLight('#fff',2.2);L.castShadow=true;L.shadow.mapSize.set(2048,2048);Object.assign(L.shadow.camera,{left:-1500,right:1500,top:1500,bottom:-1500,near:10,far:6000});L.shadow.bias=-0.0006;L.shadow.normalBias=2;S.add(L,L.target);
const fl=new T.Mesh(new T.PlaneGeometry(14000,9000),new T.MeshStandardMaterial({color:'#cfd4d8',roughness:1}));fl.receiveShadow=true;S.add(fl);
const b=s=>Uint8Array.from(atob(s),c=>c.charCodeAt(0)).buffer;
const D=await(await fetch('/d/siatki.json')).json(),K=await(await fetch('/d/klatki.json')).json(),G={},C={};
for(const k in D.siatki){let g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(new Float32Array(b(D.siatki[k].p)),3));g.setIndex(new T.BufferAttribute(new Uint32Array(b(D.siatki[k].i)),1));g=g.toNonIndexed();g.computeVertexNormals();G[k]=g}
for(const c of D.ciala){const m=new T.Mesh(G[c.s],new T.MeshStandardMaterial({color:c.c,roughness:.6,metalness:.05,side:T.DoubleSide}));m.matrixAutoUpdate=false;m.castShadow=m.receiveShadow=true;m.g=c.g;m.M=new T.Matrix4().fromArray(c.m);m.matrix.copy(m.M);C[c.n]=m;S.add(m)}
const cam=new T.PerspectiveCamera(32,W/H,20,20000);cam.up.set(0,0,1);
const cv=document.createElement('canvas');cv.width=W;cv.height=H;const x=cv.getContext('2d');
const mix=(a,b,t)=>a+(b-a)*t;
// prowadnik kablowy: ogniwa co podziałka po torze prosta, łuk, prosta; długość stała, pętla idzie o połowę drogi
const PR=D.prowadniki.map(p=>{const L=p.staly+p.ruchomy+Math.PI*p.r,n=Math.floor(L/p.podzialka),m=new T.InstancedMesh(new T.BoxGeometry(p.podzialka*.86,p.szer,p.wys),new T.MeshStandardMaterial({color:p.c,roughness:.7}),n);m.castShadow=m.receiveShadow=true;m.frustumCulled=false;S.add(m);return{...p,L,N:n,mesh:m,M:new T.Matrix4().fromArray(p.m)}});
const ogniwa=(k,Q)=>{for(const p of PR){const d=p.zn*(k.q[p.o]-p.q0),s=p.staly+d/2,G=Q[p.g]?Q[p.g].clone().multiply(p.M):p.M;
 for(let j=0;j<p.N;j++){const l=(j+.5)*p.podzialka,a=Math.PI*p.r;let x,z,f;if(l<s){x=l;z=0;f=0}else if(l<s+a){f=(l-s)/p.r;x=s+p.r*Math.sin(f);z=p.r*(1-Math.cos(f))}else{x=s-(l-s-a);z=2*p.r;f=Math.PI}
  const m=new T.Matrix4().makeRotationY(-f);m.setPosition(x,0,z);p.mesh.setMatrixAt(j,m.premultiply(G))}p.mesh.instanceMatrix.needsUpdate=true}};
window.klatka=i=>{R.shadowMap.needsUpdate=true;const k=K.klatki[i],Q={};for(const g in k.t)Q[g]=new T.Matrix4().fromArray(k.t[g]);
 const u=new Set(k.u);for(const n in C){const m=C[n];m.visible=!u.has(n);if(Q[m.g])m.matrix.multiplyMatrices(Q[m.g],m.M);m.matrixWorldNeedsUpdate=true}
 ogniwa(k,Q);
 const bx=k.q.os_x-250,c2=i>=K.ciecie;L.position.set(bx+900,-1500,3200);L.target.position.set(bx,200,800);
 const rend=(P,A,f,v)=>{cam.fov=f;cam.aspect=v[2]/v[3];cam.updateProjectionMatrix();cam.position.set(...P);cam.lookAt(...A);R.setViewport(...v);R.setScissor(...v);R.setScissorTest(true);R.render(S,cam)};
 if(c2)rend([bx-1500,-2600,1500],[bx+80,60,880],36,[0,0,W,H]);
 else{rend([bx-950,-1750,2000],[bx+50,120,1000],36,[0,0,W,H]);cam.up.set(0,1,0);rend([bx+50,130,4600],[bx+50,130,0],17,[W-376,H-316,360,300]);cam.up.set(0,0,1);
  const [px,py,pz]=k.p;cam.near=1080;rend([px-1200,py+120,pz],[px,py+120,pz-10],22,[W-376,H-632,360,300]);cam.near=20}
 x.drawImage(R.domElement,0,0);
 if(!c2){x.strokeStyle='#5b6168';x.lineWidth=2;x.strokeRect(W-376,16,360,300);x.fillStyle='rgba(255,255,255,.85)';x.fillRect(W-375,17,358,26);x.fillRect(W-375,333,358,26);x.fillStyle='#1d2226';x.font='15px sans-serif';x.fillText('Widok z góry',W-366,36);x.strokeRect(W-376,332,360,300);x.fillText('Chwytak z boku, pochylenie '+k.q.pochylenie.toFixed(1).replace('.',',')+'°',W-366,352)}
 x.fillStyle='rgba(255,255,255,.88)';x.fillRect(0,H-76,W,76);x.fillStyle='#1d2226';x.font='600 24px sans-serif';x.fillText(k.o,24,H-42);x.font='16px sans-serif';x.fillText(k.c,24,H-16);
 const q=k.q,t=['X '+q.os_x.toFixed(0)+' mm','Z '+q.os_z.toFixed(0)+' mm','J1 '+q.j1.toFixed(0)+'°','J2 '+q.j2.toFixed(0)+'°','J3 '+q.j3.toFixed(0)+'°','posuw '+q.posuw.toFixed(0)+' mm','szczęki '+q.szczeki.toFixed(0)+'°','drzwi X1 '+q.d_x1.toFixed(0)+'°'];x.font='14px monospace';t.forEach((s,j)=>x.fillText(s,W-600+(j%4)*150,H-46+(j>3?26:0)));
 return cv.toDataURL('image/jpeg',.93)};window.gotowe=1</script>`;
(async()=>{const srv=http.createServer((q,r)=>{let u=q.url;if(u=='/'){r.setHeader('content-type','text/html;charset=utf-8');return r.end(html)}
 const p=u.startsWith('/three/')?path.join(three,path.basename(u)):path.join(kat,path.basename(u));if(!fs.existsSync(p)){r.statusCode=404;return r.end()}
 r.setHeader('content-type',p.endsWith('.js')?'text/javascript':'application/json');fs.createReadStream(p).pipe(r)}).listen(0,async()=>{
 const br=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']}),pg=await br.newPage();pg.on('pageerror',e=>console.log(e.message));pg.on('console',m=>m.type()=='error'&&console.log(m.text()));
 await pg.goto('http://localhost:'+srv.address().port+'/');await pg.waitForFunction('window.gotowe',null,{timeout:60000});fs.mkdirSync(kat+'/k',{recursive:true});
 for(let i=+od;i<+do_;i+=+krok){if(fs.existsSync(kat+'/k/'+String(i).padStart(5,'0')+'.jpg'))continue;const d=await pg.evaluate(i=>klatka(i),i);fs.writeFileSync(kat+'/k/'+String(i).padStart(5,'0')+'.jpg',Buffer.from(d.split(',')[1],'base64'))}
 await br.close();srv.close()})})();
