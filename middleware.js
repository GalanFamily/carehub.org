// Host routing and the dev gate.
//
// carehub.org and maplecommunity.org forward to maple.carehub.org, which serves
// the under-construction holding page for every path except the files that
// page itself needs. (The one-page site, home.html, stays in the repo unserved;
// point HOLDING at it and add it to OPEN to bring it back.) Every other host (dev.carehub.org, preview
// deployments, anything unexpected) requires HTTP Basic auth with the password
// in the DEV_GATE_PASSWORD environment variable, and is refused if it is unset.
// mingo, trellis, hub, maplecal, maplemed and maplehub .carehub.org are studies of the dev page:
// behind the same password, each showing its own page at "/".
export const config = { matcher: "/:path*" };

const HOLDING = {
  "maple.carehub.org": "/under-construction.html",
};

const BRAND = {
  "mingo.carehub.org": "/mingo.html",
  "trellis.carehub.org": "/trellis.html",
  "hub.carehub.org": "/carehub.html",
  "maplecal.carehub.org": "/maplecal.html",
  "maplemed.carehub.org": "/maplemed.html",
  "maplehub.carehub.org": "/maplehub.html",
};

// Public hostnames that forward to maple.carehub.org for now.
const FORWARD = new Set([
  "carehub.org",
  "www.carehub.org",
  "maplecommunity.org",
  "www.maplecommunity.org",
  "carehub-org.vercel.app",
]);

const OPEN = /^\/(assets\/|holding\.css$|under-construction\.html$|favicon)/;

function rewriteTo(request, pathname) {
  const url = new URL(request.url);
  url.pathname = pathname;
  url.search = "";
  return new Response(null, { headers: { "x-middleware-rewrite": url.toString() } });
}

function safeEqual(a, b) {
  if (typeof a !== "string" || typeof b !== "string" || a.length !== b.length) return false;
  let diff = 0;
  for (let i = 0; i < a.length; i++) diff |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return diff === 0;
}

export default function middleware(request) {
  const host = (request.headers.get("host") || "").toLowerCase().split(":")[0];
  const url = new URL(request.url);

  if (FORWARD.has(host)) {
    const target = new URL(request.url);
    target.protocol = "https:";
    target.host = "maple.carehub.org";
    return Response.redirect(target.toString(), 307);
  }

  const holding = HOLDING[host];
  if (holding) {
    if (OPEN.test(url.pathname)) return;
    return rewriteTo(request, holding);
  }

  const expected = process.env.DEV_GATE_PASSWORD;
  if (expected) {
    const auth = request.headers.get("authorization") || "";
    if (auth.startsWith("Basic ")) {
      let decoded = "";
      try { decoded = atob(auth.slice(6)); } catch (e) { decoded = ""; }
      const password = decoded.slice(decoded.indexOf(":") + 1);
      if (safeEqual(password, expected)) {
        const page = BRAND[host];
        if (page && (url.pathname === "/" || url.pathname === "/index.html")) return rewriteTo(request, page);
        return;
      }
    }
  }
  return new Response("Authentication required", {
    status: 401,
    headers: { "WWW-Authenticate": `Basic realm="${BRAND[host] ? "Preview" : "Maple dev"}", charset="UTF-8"`, "Cache-Control": "no-store" },
  });
}
