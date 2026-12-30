// Safari only plays audio from a server that can send part of a file, so songs are cut to the range it asks for.
export default {
  async fetch(request, env) {
    const res = await env.ASSETS.fetch(new Request(request.url, { method: "GET" }));
    if (!res.ok) return res;
    const headers = new Headers(res.headers), range = /^bytes=(\d*)-(\d*)$/.exec(request.headers.get("range") || "");
    headers.set("accept-ranges", "bytes");
    headers.set("cache-control", "public, max-age=3600");
    if (!range || (!range[1] && !range[2])) return new Response(request.method === "HEAD" ? null : res.body, { headers });
    const body = await res.arrayBuffer(), size = body.byteLength;
    const start = range[1] ? +range[1] : Math.max(0, size - range[2]), end = range[1] && range[2] ? Math.min(+range[2], size - 1) : size - 1;
    if (start >= size || start > end) return new Response(null, { status: 416, headers: { "content-range": `bytes */${size}` } });
    headers.set("content-range", `bytes ${start}-${end}/${size}`);
    headers.set("content-length", end - start + 1);
    headers.delete("etag");
    return new Response(request.method === "HEAD" ? null : body.slice(start, end + 1), { status: 206, headers });
  },
};
