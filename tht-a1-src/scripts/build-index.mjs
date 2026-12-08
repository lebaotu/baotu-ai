import { mkdir, readFile, writeFile } from "node:fs/promises";
import path from "node:path";
import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const dist = path.join(root, "dist-pages");

const built = spawnSync("npx", ["vite", "build", "--config", "vite.pages.config.ts"], {
  cwd: root,
  stdio: "inherit",
});
if (built.status !== 0) process.exit(built.status ?? 1);

function dataUri(buf, mime) {
  return `data:${mime};base64,${buf.toString("base64")}`;
}

const html = await readFile(path.join(dist, "index.html"), "utf8");
const cssName = html.match(/href="([^"]+\.css)"/)?.[1]?.replace(/^\.\//, "");
const jsName = html.match(/src="([^"]+\.js)"/)?.[1]?.replace(/^\.\//, "");
if (!cssName || !jsName) throw new Error("Không thấy css/js sau khi build");
let css = await readFile(path.join(dist, cssName), "utf8");
let js = await readFile(path.join(dist, jsName), "utf8");
const logo = dataUri(await readFile(path.join(root, "pages/public/logo-hnh.png")), "image/png");
const qr = dataUri(await readFile(path.join(root, "pages/public/qr-truong.png")), "image/png");
const fav = dataUri(await readFile(path.join(root, "pages/public/favicon.svg")), "image/svg+xml");
js = js.split("logo-hnh.png").join(logo).split("qr-truong.png").join(qr);
css = css.replaceAll(/\/\*# sourceMappingURL=.*?\*\//g, "");

let page = `<!doctype html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Soạn đề Tin học trẻ bảng A1</title>
<meta name="description" content="Soạn đề luyện tập Tin học trẻ bảng A1, chạy Python trên web và chấm theo subtest.">
<link rel="icon" href="${fav}">
<meta property="og:title" content="Soạn đề Tin học trẻ bảng A1">
<meta property="og:description" content="Tạo đề, làm bài Python và chấm subtest ngay trên trình duyệt.">
<meta property="og:image" content="https://lebaotu.github.io/baotu-ai/tht-a1/og.jpg">
<style>${css}</style>
</head>
<body>
<div id="root"></div>
<script>${js}</script>
</body>
</html>`;
page = page.replaceAll(/\s+crossorigin(="[^"]*")?/gi, "");

const out = path.join(root, "dist");
await mkdir(out, { recursive: true });
await writeFile(path.join(out, "index.html"), page);
console.log("Đã ghi", path.join(out, "index.html"), page.length);
