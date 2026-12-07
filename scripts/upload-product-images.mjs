import { readFile, readdir } from "node:fs/promises";
import { basename, extname, join } from "node:path";

const workerUrl = process.env.WORKER_URL?.replace(/\/$/, "");
const adminToken = process.env.ADMIN_TOKEN;
const imageDirectory = join(process.cwd(), "public", "images");
const allowedTypes = new Map([[".jpg", "image/jpeg"], [".jpeg", "image/jpeg"], [".png", "image/png"], [".webp", "image/webp"]]);
const nonProductImages = new Set(["hero-morning"]);

if (!workerUrl || !adminToken) {
  console.error("Thiếu WORKER_URL hoặc ADMIN_TOKEN.");
  process.exit(1);
}

const entries = await readdir(imageDirectory, { withFileTypes: true });
const images = entries.filter((entry) => entry.isFile() && allowedTypes.has(extname(entry.name).toLowerCase()) && !nonProductImages.has(basename(entry.name, extname(entry.name))));
let uploaded = 0;
const failures = [];

for (const image of images) {
  const extension = extname(image.name).toLowerCase();
  const productId = basename(image.name, extension);
  const bytes = await readFile(join(imageDirectory, image.name));
  const form = new FormData();
  form.set("file", new Blob([bytes], { type: allowedTypes.get(extension) }), image.name);
  process.stdout.write(`Đang upload ${image.name} → ${productId} ... `);
  try {
    const response = await fetch(`${workerUrl}/api/admin/products/${encodeURIComponent(productId)}/image`, {
      method: "POST", headers: { Authorization: `Bearer ${adminToken}` }, body: form
    });
    const result = await response.json().catch(() => ({}));
    if (!response.ok) throw new Error(result.error || `HTTP ${response.status}`);
    uploaded += 1;
    console.log("OK");
  } catch (error) {
    const message = error instanceof Error ? error.message : String(error);
    failures.push(`${image.name}: ${message}`);
    console.log(`LỖI — ${message}`);
  }
}

console.log(`\nHoàn tất: ${uploaded}/${images.length} ảnh upload thành công.`);
if (failures.length) {
  failures.forEach((failure) => console.error(`- ${failure}`));
  process.exitCode = 1;
}
