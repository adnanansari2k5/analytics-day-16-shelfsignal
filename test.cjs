const fs=require('fs'),assert=require('assert/strict'),nodes={};
const document={getElementById:k=>nodes[k]??={}};
const src=fs.readFileSync('ShelfSignal.html','utf8').split('<script>')[1].split('</script>')[0];
eval(src+`
assert(nodes.rank.innerHTML.startsWith('<article>Size M'));
nodes.rate.onclick();assert(nodes.rank.innerHTML.startsWith('<article>Size L'));
for (const row of fs.readFileSync('results.csv','utf8').trim().split(/\\r?\\n/).slice(1)){
 const [s,u,a,d,v]=row.split(',');
 assert.deepEqual(data.find(r=>r[0]===s),[s,+u,+d]);
 assert.equal(+u/+d,+v)
}
console.log('Both rankings and all three sizes verified')
`)
