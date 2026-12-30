// Postador Worker buffer Cloudflare sem tunel. R2 nao ativado na conta
// (API 10042, exige dashboard/pagamento): corpo comprimido em KV+D1,
// indice D1. Container = header JSON + subpacotes gzip de ate 40 papers.
// Cron */5 posta pelo relay, teto 40/5, apaga container ao terminar
// (libera espaco). Sem chave no codigo: INGEST_KEY secret binding.
import { DurableObject } from "cloudflare:workers";
const LIMIT = 40;
export class BlobStore extends DurableObject {
  constructor(ctx, env) { super(ctx, env); this.sql = ctx.storage.sql;
    this.sql.exec("CREATE TABLE IF NOT EXISTS chunks(i INTEGER PRIMARY KEY,data BLOB)"); }
  async put(buf) { const u = new Uint8Array(buf);
    this.sql.exec("DELETE FROM chunks");
    for (let i=0, n=0; i<u.length; i+=262144, n++)
      this.sql.exec("INSERT INTO chunks(i,data) VALUES(?,?)", n, u.subarray(i, i+262144));
    return u.length; }
  async get() { const rows=[...this.sql.exec("SELECT data FROM chunks ORDER BY i")];
    if (!rows.length) return null;
    const parts=rows.map(r=>new Uint8Array(r.data));
    const out=new Uint8Array(parts.reduce((a,b)=>a+b.length,0)); let o=0;
    for (const x of parts){out.set(x,o);o+=x.length;} return out; }
  async del() { this.sql.exec("DELETE FROM chunks"); return true; }
}
const CAPS={kv:950e6,d1_1:450e6,d1_2:450e6,d1_3:450e6,d1_4:450e6,d1_5:450e6,d1_6:450e6,d1_7:450e6,d1_8:450e6,d1_9:450e6};
function dbOf(env,source){return source.startsWith("d1_")?env["DB"+source.slice(3)]:env.DB;}
async function putBuf(env,k,source,buf){
  if(source==="kv") return env.KV.put(k,buf);
  if(source==="do") return env.BLOBS.getByName(k).put(new Uint8Array(buf));
  const db=dbOf(env,source);
  await db.prepare("CREATE TABLE IF NOT EXISTS blobs(k TEXT PRIMARY KEY,data BLOB)").run();
  return db.prepare("INSERT OR REPLACE INTO blobs(k,data) VALUES(?,?)").bind(k,buf).run(); }
async function getBuf(env,k,source){
  if(source==="kv") return env.KV.get(k,"arrayBuffer");
  if(source==="do"){const u=await env.BLOBS.getByName(k).get();return u?u.buffer.slice(u.byteOffset,u.byteOffset+u.byteLength):null;}
  const r=await dbOf(env,source).prepare("SELECT data FROM blobs WHERE k=?").bind(k).first(); return r?.data; }
async function delBuf(env,k,source){
  if(source==="kv") return env.KV.delete(k);
  if(source==="do") return env.BLOBS.getByName(k).del();
  return dbOf(env,source).prepare("DELETE FROM blobs WHERE k=?").bind(k).run(); }
let INITED=false;
async function bump(env,deltas){for(const[k,d]of Object.entries(deltas)){if(!d)continue;
 await env.DB.prepare("INSERT INTO meta_postador(k,v) VALUES(?,?) ON CONFLICT(k) DO UPDATE SET v=CAST(v AS INTEGER)+?").bind(k,String(d),d).run();}}
async function init(env) {
  if(INITED) return; INITED=true;
  await env.DB.batch([
    env.DB.prepare("CREATE TABLE IF NOT EXISTS containers(id INTEGER PRIMARY KEY AUTOINCREMENT,k TEXT UNIQUE,source TEXT,subs_total INTEGER,subs_done INTEGER DEFAULT 0,papers INTEGER,bytes INTEGER,state TEXT DEFAULT 'waiting',lease_until INTEGER DEFAULT 0)"),
    env.DB.prepare("CREATE TABLE IF NOT EXISTS blobs(k TEXT PRIMARY KEY,data BLOB)"),
    env.DB.prepare("CREATE TABLE IF NOT EXISTS leftover(id INTEGER PRIMARY KEY CHECK(id=1),data TEXT)"),
    env.DB.prepare("CREATE TABLE IF NOT EXISTS window_postador(id INTEGER PRIMARY KEY,sent INTEGER DEFAULT 0)"),
    env.DB.prepare("CREATE TABLE IF NOT EXISTS meta_postador(k TEXT PRIMARY KEY,v TEXT)"),
    env.DB.prepare("CREATE INDEX IF NOT EXISTS idx_containers_state_id ON containers(state,id)"),
  ]);
  // Contadores em meta (correcao 7555073): status GROUP BY varria containers
  // e estourou rows read D1. Inicializa 1x, depois so incrementa.
  const c=await env.DB.prepare("SELECT v FROM meta_postador WHERE k='c_waiting_papers'").first();
  if(!c){
    const rows=await env.DB.prepare("SELECT source,state,COUNT(*) containers,SUM(papers) papers,SUM(bytes) bytes FROM containers GROUP BY source,state").all();
    const m={c_waiting_papers:0,c_waiting_containers:0,c_done_containers:0,c_waiting_bytes:0};
    for(const r of rows.results||[]){
      if(r.state==='waiting'){m.c_waiting_papers+=r.papers||0;m.c_waiting_containers+=r.containers||0;m.c_waiting_bytes+=r.bytes||0;
        m['c_'+r.source+'_papers']=r.papers||0;m['c_'+r.source+'_containers']=r.containers||0;m['c_'+r.source+'_bytes']=r.bytes||0;}
      if(r.state==='done')m.c_done_containers+=r.containers||0;}
    // sent_total ja conta enviados; waiting inicial desconta enviados em subs parciais via meta existente se houver
    await env.DB.batch(Object.entries(m).map(([k,v])=>env.DB.prepare("INSERT OR REPLACE INTO meta_postador(k,v) VALUES(?,?)").bind(k,String(v))));
  }
}
async function gunzip(bytes) {
  const s = new Blob([bytes]).stream().pipeThrough(new DecompressionStream("gzip"));
  return await new Response(s).json();
}
async function gzipB64(obj) {
  const s = new Blob([JSON.stringify(obj)]).stream().pipeThrough(new CompressionStream("gzip"));
  const buf = new Uint8Array(await new Response(s).arrayBuffer());
  let bin = ""; for (let i = 0; i < buf.length; i += 8192) bin += String.fromCharCode(...buf.subarray(i, i + 8192));
  return btoa(bin);
}
function parseContainer(buf) {
  const u = new Uint8Array(buf);
  const hlen = new DataView(buf).getUint32(0);
  const header = JSON.parse(new TextDecoder().decode(u.subarray(4, 4 + hlen)));
  return { u, header };
}
async function sendArticles(env, articles, now) {
  let sent = 0, dropped = 0; const remaining = []; const deliveredSlugs = [];
  for (let i = 0; i < articles.length; i += 4) {
    const chunk = articles.slice(i, i + 4);
    try {
      const res = await env.RELAY.fetch(env.RELAY_URL, {
        method: "POST", headers: { "content-type": "application/json" },
        body: JSON.stringify({ submitter: env.SUBMITTER, articles: chunk })
      });
      const out = await res.json().catch(() => ({}));
      await env.DB.prepare("INSERT OR REPLACE INTO meta_postador(k,v) VALUES('last_relay',?)")
        .bind(JSON.stringify({ at: now, status: res.status, delivered: (out.delivered || []).length, error: String(out.error || "").slice(0, 200) })).run();
      const delivered = new Set((out.delivered || []).map(d => d.slug));
      const reprovados = new Set((out.errors || []).filter(e => e && e.slug).map(e => e.slug));
      for (const a of chunk) {
        if (delivered.has(a.slug)) { sent++; deliveredSlugs.push(a.slug); }
        else if (res.status === 422 && reprovados.has(a.slug)) { dropped++; }
        else remaining.push(a);
      }
    } catch { remaining.push(...chunk); }
  }
  return { sent, dropped, remaining, deliveredSlugs };
}
export default {
  async fetch(request, env) {
    if (request.headers.get("x-ingest-key") !== env.INGEST_KEY)
      return Response.json({ ok: false, error: "unauthorized" }, { status: 401 });
    await init(env);
    const url = new URL(request.url);
    if (request.method === "GET" && url.pathname === "/status") {
      // Status leve 7555073: so meta (contadores), sem GROUP BY/varredura.
      const meta = await env.DB.prepare("SELECT k,v FROM meta_postador").all();
      const m={}; for(const r of meta.results||[]) m[r.k]=r.v;
      const counts={waiting_papers:+m.c_waiting_papers||0,waiting_containers:+m.c_waiting_containers||0,
        kv_papers:+m.c_kv_papers||0,d1_papers:+m.c_d1_papers||0,do_papers:+m.c_do_papers||0,
        sent_total:+m.sent_total||0,waiting_bytes:+m.c_waiting_bytes||0,caps_bytes:CAPS,source_bytes:Object.fromEntries(Object.keys(CAPS).concat(['d1','do']).map(x=>[x,+m['c_'+x+'_bytes']||0])),source_papers:Object.fromEntries(Object.keys(CAPS).concat(['d1','do']).map(x=>[x,+m['c_'+x+'_papers']||0]))};
      return Response.json({ ok: true, counts, meta: meta.results });
    }
    if (request.method === "GET" && url.pathname === "/keys") {
      const rows = await env.DB.prepare("SELECT k,source,state,subs_done,subs_total,papers FROM containers ORDER BY id LIMIT 40").all();
      return Response.json({ ok: true, containers: rows.results });
    }
    if (request.method === "GET" && url.pathname === "/slugs") {
      const k = url.searchParams.get("k") || "";
      const c = await env.DB.prepare("SELECT * FROM containers WHERE k=?").bind(k).first();
      if (!c) return Response.json({ ok: false }, { status: 404 });
      const buf = await getBuf(env, k, c.source);
      if (!buf) return Response.json({ ok: true, slugs: [], missing: true });
      const { header } = parseContainer(buf);
      return Response.json({ ok: true, slugs: header.slugs || [] });
    }
    if (request.method === "GET" && url.pathname === "/containers") {
      // Lista limitada por prefixo (leva pequena da alternancia), sem varrer fila.
      const prefix = (url.searchParams.get("prefix") || "").replace(/[^a-z0-9-]/gi, "");
      const limit = Math.min(20, Math.max(1, +(url.searchParams.get("limit") || 5)));
      if (!prefix) return Response.json({ ok: false, error: "prefix" }, { status: 400 });
      const rows = await env.DB.prepare(
        "SELECT id,k,source,papers,bytes,subs_done,subs_total,state FROM containers WHERE k LIKE ? AND state='waiting' AND subs_done=0 ORDER BY id LIMIT ?")
        .bind(prefix + "%", limit).all();
      return Response.json({ ok: true, containers: rows.results });
    }
    if (request.method === "GET" && url.pathname === "/download-container") {
      // Recuperacao autenticada (ordem Paulo 2026-12-30): so container
      // waiting ainda nao postado; nao altera fila nem contadores.
      const k = url.searchParams.get("k") || "";
      const c = await env.DB.prepare("SELECT * FROM containers WHERE k=?").bind(k).first();
      if (!c || c.state !== "waiting" || c.subs_done > 0) return Response.json({ ok: false, error: "not downloadable" }, { status: 400 });
      const buf = await getBuf(env, k, c.source);
      if (!buf) return Response.json({ ok: false, error: "missing" }, { status: 404 });
      const u = new Uint8Array(buf); let bin = "";
      for (let i = 0; i < u.length; i += 8192) bin += String.fromCharCode(...u.subarray(i, i + 8192));
      return Response.json({ ok: true, source: c.source, papers: c.papers, bytes: c.bytes, b64: btoa(bin) });
    }
    if (request.method === "POST" && url.pathname === "/delete-container") {
      const k = url.searchParams.get("k") || "";
      const c = await env.DB.prepare("SELECT * FROM containers WHERE k=?").bind(k).first();
      if (!c || c.state !== "waiting" || c.subs_done > 0) return Response.json({ ok: false, error: "not deletable" }, { status: 400 });
      await delBuf(env, k, c.source);
      await env.DB.prepare("DELETE FROM containers WHERE k=?").bind(k).run();
      await bump(env,{c_waiting_papers:-c.papers,c_waiting_containers:-1,c_waiting_bytes:-c.bytes,['c_'+c.source+'_papers']:-c.papers,['c_'+c.source+'_containers']:-1,['c_'+c.source+'_bytes']:-c.bytes});
      return Response.json({ ok: true, deleted: k, papers: c.papers, bytes: c.bytes, source: c.source });
    }
    if (request.method === "POST" && url.pathname === "/cleanup-old") {
      const u = await env.DB.prepare("UPDATE buffer_postador SET payload='' WHERE state='sent' AND payload<>''").run().catch(() => ({ meta: { changes: 0 } }));
      return Response.json({ ok: true, cleaned: u.meta.changes || 0 });
    }
    if (request.method === "POST" && url.pathname === "/container") {
      const k = url.searchParams.get("k") || "";
      let source = url.searchParams.get("source") || "";
      if (!k || !["kv", "d1", "do","auto",...Object.keys(CAPS)].includes(source)) return Response.json({ ok: false, error: "k/source" }, { status: 400 });
      const exists = await env.DB.prepare("SELECT k FROM containers WHERE k=?").bind(k).first();
      if (exists) return Response.json({ ok: true, exists: true });
      const buf = await request.arrayBuffer();
      if(source==="auto"){ // repartido 5GB: menor fracao do teto, sem varrer fila (so contadores meta)
        const meta=await env.DB.prepare("SELECT k,v FROM meta_postador WHERE k LIKE 'c_%_bytes'").all();
        const m={}; for(const r of meta.results||[]) m[r.k]=+r.v||0;
        source=Object.keys(CAPS).filter(x=>(m['c_'+x+'_bytes']||0)+buf.byteLength<=CAPS[x])
          .sort((a,b)=>(m['c_'+a+'_bytes']||0)/CAPS[a]-(m['c_'+b+'_bytes']||0)/CAPS[b])[0];
        if(!source) return Response.json({ok:false,error:"5GB repartido cheio"},{status:507});
      }
      const { header } = parseContainer(buf);
      try{await putBuf(env,k,source,buf);}catch(e){return Response.json({ok:false,error:String(e&&e.stack||e)},{status:500});}
      const ins=await env.DB.prepare("INSERT OR IGNORE INTO containers(k,source,subs_total,papers,bytes) VALUES(?,?,?,?,?)")
        .bind(k, source, header.subs.length, header.papers, buf.byteLength).run();
      if(ins.meta.changes) await bump(env,{c_waiting_papers:header.papers,c_waiting_containers:1,c_waiting_bytes:buf.byteLength,['c_'+source+'_papers']:header.papers,['c_'+source+'_containers']:1,['c_'+source+'_bytes']:buf.byteLength});
      return Response.json({ ok: true, inserted: true, source, papers: header.papers, bytes: buf.byteLength });
    }
    return Response.json({ ok: false, error: "not found" }, { status: 404 });
  },
  async scheduled(event, env, ctx) {
    await init(env);
    const now = Math.floor(event.scheduledTime / 1000);
    const windowId = Math.floor(now / 300);
    await env.DB.prepare("INSERT OR IGNORE INTO window_postador(id,sent) VALUES(?,0)").bind(windowId).run();
    const w = await env.DB.prepare("SELECT sent FROM window_postador WHERE id=?").bind(windowId).first();
    let quota = Math.max(0, LIMIT - (w?.sent || 0));
    if (!quota) return;
    let articles = null, container = null;
    const left = await env.DB.prepare("SELECT data FROM leftover WHERE id=1").first();
    if (left?.data) {
      const bin = atob(left.data); const bytes = new Uint8Array(bin.length);
      for (let i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
      articles = await gunzip(bytes);
    } else {
      container = await env.DB.prepare(
        "SELECT * FROM containers WHERE state='waiting' AND subs_done<subs_total AND lease_until<? ORDER BY id LIMIT 1").bind(now).first();
      if (!container) return; // vazio: nao chama relay
      await env.DB.prepare("UPDATE containers SET lease_until=? WHERE id=?").bind(now + 240, container.id).run();
      const buf = await getBuf(env, container.k, container.source);
      if (!buf) {
        await env.DB.prepare("UPDATE containers SET state='missing' WHERE id=?").bind(container.id).run();
        return;
      }
      const { u, header } = parseContainer(buf);
      const sub = header.subs[container.subs_done];
      articles = await gunzip(u.subarray(sub.off, sub.off + sub.len));
    }
    { const by={}; for(const a of articles)(by[a.discipline||'?']??=[]).push(a);
      const ds=Object.keys(by).sort(); articles=[];
      for(let i=0;ds.some(d=>i<by[d].length);i++) for(const d of ds) if(i<by[d].length) articles.push(by[d][i]); }
    const batch = articles.slice(0, quota);
    const rest = articles.slice(quota);
    const { sent, dropped, remaining, deliveredSlugs } = await sendArticles(env, batch, now);
    const keep = [...remaining, ...rest];
    if (keep.length) {
      await env.DB.prepare("INSERT OR REPLACE INTO leftover(id,data) VALUES(1,?)").bind(await gzipB64(keep)).run();
    } else {
      await env.DB.prepare("DELETE FROM leftover WHERE id=1").run();
    }
    if (container) {
      const done = container.subs_done + 1;
      if (done >= container.subs_total) {
        await delBuf(env, container.k, container.source);
        await env.DB.prepare("UPDATE containers SET subs_done=?,state='done',lease_until=0 WHERE id=?").bind(done, container.id).run();
        await bump(env,{c_waiting_containers:-1,c_done_containers:1,c_waiting_bytes:-container.bytes,['c_'+container.source+'_containers']:-1,['c_'+container.source+'_bytes']:-container.bytes});
      } else {
        await env.DB.prepare("UPDATE containers SET subs_done=?,lease_until=0 WHERE id=?").bind(done, container.id).run();
      }
    }
    await bump(env,{c_waiting_papers:-(sent+dropped),
      ...(container?{['c_'+container.source+'_papers']:-(sent+dropped)}:{})});
    await env.DB.prepare("UPDATE window_postador SET sent=sent+? WHERE id=?").bind(sent, windowId).run();
    await env.DB.prepare("INSERT OR REPLACE INTO meta_postador(k,v) VALUES('last_tick',?)")
      .bind(JSON.stringify({ at: now, claimed: batch.length, sent, remaining: keep.length, delivered: deliveredSlugs })).run();
    const tot = await env.DB.prepare("SELECT v FROM meta_postador WHERE k='sent_total'").first();
    await env.DB.prepare("INSERT OR REPLACE INTO meta_postador(k,v) VALUES('sent_total',?)")
      .bind(String((parseInt(tot?.v || "0") || 0) + sent)).run();
  }
};
