import {NodeIO} from '@gltf-transform/core'; import {ALL_EXTENSIONS} from '@gltf-transform/extensions'; import {MeshoptDecoder} from 'meshoptimizer'; import fs from 'fs';
await MeshoptDecoder.ready; const io=new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({'meshopt.decoder':MeshoptDecoder});
const D=process.argv[2]; fs.mkdirSync('an',{recursive:true}); let n=0;
for(const f of fs.readdirSync(D)){const d=await io.read(D+f);const r=d.getRoot(); const nodes={}; for(const x of r.listNodes()){const p=x.getParentNode();nodes[x.getName()]={p:p?p.getName():null,t:x.getTranslation(),r:x.getRotation(),s:x.getScale()}}
const A=r.listAnimations().map(a=>({n:a.getName(),c:a.listChannels().map(c=>({b:c.getTargetNode()?.getName(),p:c.getTargetPath(),i:c.getSampler().getInterpolation(),t:Array.from(c.getSampler().getInput().getArray()),o:Array.from(c.getSampler().getOutput().getArray()),k:c.getSampler().getOutput().getNormalized(),y:c.getSampler().getOutput().getComponentType()}))}));
fs.writeFileSync('an/'+f.replace('.glb','.json'),JSON.stringify({nodes,A})); n++} console.log('dibuka',n)
