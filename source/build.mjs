import {readFileSync,writeFileSync,mkdirSync} from 'node:fs';
import {dirname,join} from 'node:path';
import {fileURLToPath} from 'node:url';
const root=dirname(fileURLToPath(import.meta.url));
let html=readFileSync(join(root,'Лига-супергероев.html'),'utf8');
html=html.replace("'./three.module.min.js'", "'data:text/javascript;base64,"+readFileSync(join(root,'three.module.min.js')).toString('base64')+"'");
writeFileSync(join(root,'Лига-супергероев-ИГРАТЬ.html'),html);mkdirSync(join(root,'dist'),{recursive:true});writeFileSync(join(root,'dist/index.html'),html);console.log('Готово: Лига-супергероев-ИГРАТЬ.html');
