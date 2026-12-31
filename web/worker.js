// Safari only plays audio from a server that can send part of a file, so songs and films are cut to the range it asks for.
export default {
  async fetch(request, env) {
    const res = await env.ASSETS.fetch(new Request(request.url, { method: "GET" }));
    if (!res.ok) return res;
    const headers = new Headers(res.headers), range = /^bytes=(\d*)-(\d*)$/.exec(request.headers.get("range") || "");
    headers.set("accept-ranges", "bytes");
    headers.set("cache-control", "public, max-age=3600");
    if (!range || (!range[1] && !range[2])) return new Response(request.method === "HEAD" ? null : res.body, { headers });
    const size = +res.headers.get("content-length") || (await res.clone().arrayBuffer()).byteLength;
    const start = range[1] ? +range[1] : Math.max(0, size - range[2]), end = range[1] && range[2] ? Math.min(+range[2], size - 1) : size - 1;
    if (start >= size || start > end) return new Response(null, { status: 416, headers: { "content-range": `bytes */${size}` } });
    headers.set("content-range", `bytes ${start}-${end}/${size}`);
    headers.set("content-length", end - start + 1);
    headers.delete("etag");
    if (request.method === "HEAD") return new Response(null, { status: 206, headers });
    // Passed on piece by piece: a film is 20 MB, too much to hold in memory for every request.
    let at = 0;
    const cut = new TransformStream({ transform(chunk, out) {
      const a = Math.max(0, start - at), b = Math.min(chunk.length, end + 1 - at);
      if (a < b) out.enqueue(chunk.subarray(a, b));
      at += chunk.length; if (at > end) out.terminate();
    } });
    return new Response(res.body.pipeThrough(cut).pipeThrough(new FixedLengthStream(end - start + 1)), { status: 206, headers });
  },
};
