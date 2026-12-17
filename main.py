import os

ENTRY = """// main.mjs: dedupe CSV data rows; first occurrence and order win.
import {readFileSync,writeFileSync,readdirSync,mkdirSync} from 'node:fs';
mkdirSync('/output',{recursive:true});
for (const file of readdirSync('/input')) {
  if (!file.endsWith('.in')) continue;
  const text=readFileSync('/input/'+file,'utf8');
  const lines=text===''?[]:text.split('\\n');
  if (lines.at(-1)==='') lines.pop(); // final newline, not a row
  if (lines.length>1&&lines.at(-1)==='') lines.pop(); // one trailing blank
  const seen=new Set(),out=[];
  for (let i=0;i<lines.length;i++) {
    let line=lines[i];
    if (line.endsWith('\\r')) line=line.slice(0,-1); // CRLF is the same row
    if (i===0) out.push(line); // header once, unchanged
    else if (!seen.has(line)) {seen.add(line);out.push(line);}
  }
  writeFileSync('/output/'+file.slice(0,-3)+'.out',
    out.length?out.join('\\n')+'\\n':'');
}
"""

os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8') as f:
    f.write(ENTRY)
