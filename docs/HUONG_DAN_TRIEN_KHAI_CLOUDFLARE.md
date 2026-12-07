# Hướng dẫn triển khai Mộc Café lên Cloudflare — từng bước cho người mới

Tài liệu này hướng dẫn đưa **đúng project hiện tại** lên Internet. Project gồm giao diện khách, trang quản trị, API Hono, D1, R2, chatbot RAG dùng Workers AI + Vectorize, GHN và VNPay (hai tích hợp sau là tùy chọn).

> Không đưa `ADMIN_TOKEN`, token GHN, hash secret VNPay, số tài khoản bí mật hoặc URL ingest riêng vào GitHub/ảnh chụp màn hình. Những giá trị này được nhập bằng Cloudflare Secret.

## 1. Kết quả mong đợi

Sau khi hoàn tất, bạn có một Worker tên `moc-cafe-ordering` với các URL sau:

| URL | Ý nghĩa |
|---|---|
| `https://<worker>.workers.dev/` | Website đặt món |
| `https://<worker>.workers.dev/admin.html` | Trang quản trị |
| `https://<worker>.workers.dev/api/health` | Kiểm tra Worker |
| `https://<worker>.workers.dev/api/chat` | API chatbot, gọi bằng POST |

Khi đã có domain riêng, thay `<worker>.workers.dev` bằng domain của bạn. Không cần đổi frontend vì website và API dùng cùng một Worker.

## 2. Hiểu 5 thành phần trước khi làm

| Thành phần | Dùng để làm gì trong project |
|---|---|
| Cloudflare Workers | Chạy `src/index.ts`, phục vụ API và giao diện trong `public/` |
| D1 | Lưu `products`, `orders`, `order_items` |
| R2 | Lưu ảnh sản phẩm upload qua admin |
| Workers AI | Tạo embedding và câu trả lời chatbot |
| Vectorize | Lưu vector FAQ để chatbot tìm nội dung liên quan |

Chatbot không tự lấy giá từ vector database. Mỗi câu hỏi, backend đọc menu đang bán trực tiếp từ D1; Vectorize chỉ cung cấp FAQ/policy liên quan. Vì vậy giá/menu trong câu trả lời dùng dữ liệu D1 hiện tại.

## 3. Điều kiện cần có

1. Tài khoản Cloudflare đã đăng nhập được tại <https://dash.cloudflare.com>.
2. Node.js 20.19+ hoặc 22.12+.
3. PowerShell/Terminal mở ở thư mục gốc project (nơi có `package.json`, `wrangler.jsonc`).
4. R2 phải được bật trên Cloudflare Dashboard. Nếu Cloudflare yêu cầu billing profile để bật R2/Workers AI/Vectorize, hãy hoàn tất bước đó trước.

Kiểm tra Node và cài thư viện:

```powershell
node --version
npm install
```

Đăng nhập Cloudflare và kiểm tra tài khoản đang dùng:

```powershell
npx wrangler login
npx wrangler whoami
```

Nếu `whoami` không hiển thị đúng tài khoản, đăng xuất/đăng nhập lại trước khi tạo tài nguyên. Không tiếp tục với một account Cloudflare khác vì D1/R2/Vectorize phải cùng account với Worker.

## 4. Kiểm tra cấu hình project trước khi deploy

Mở `wrangler.jsonc`. Các binding source đang dùng là:

| Binding | Phải tồn tại | Dùng ở đâu |
|---|---|---|
| `DB` | D1 `moc-cafe-db` | Menu, đơn hàng |
| `PRODUCT_IMAGES` | R2 `moc-cafe-product-images` | Ảnh sản phẩm |
| `AI` | Workers AI | Chatbot |
| `MENU_VECTORIZE` | Vectorize `moc-cafe-menu` | FAQ chatbot |
| `ASSETS` | Workers Assets | File trong `public/` |

### Lưu ý rất quan trọng về binding dư

File hiện còn khai báo `moc_cafe_db` và R2 binding `s` trỏ tới bucket `coffee-shop-images`. `src/index.ts` không dùng hai binding này. Tuy nhiên Wrangler vẫn có thể yêu cầu các resource đó tồn tại lúc deploy. Có hai lựa chọn an toàn:

1. Tạo các resource/bucket này nếu bạn muốn giữ nguyên cấu hình; hoặc
2. Chỉ sau khi đã sao lưu `wrangler.jsonc` và xác nhận không còn code nào dùng chúng, xóa binding dư rồi chạy `npm run typecheck`.

Nếu bạn là người mới, cách ít rủi ro hơn là **giữ cấu hình và tạo đủ resource**. Không tự đổi `database_id` thành toàn số 0 hoặc copy ID của account khác.

## 5. Tạo hoặc kiểm tra D1

Liệt kê database hiện có:

```powershell
npx wrangler d1 list
```

Nếu thấy `moc-cafe-db`, mở `wrangler.jsonc` và chắc rằng `d1_databases` binding `DB` có đúng `database_id` của database đó.

Nếu chưa thấy, tạo mới:

```powershell
npx wrangler d1 create moc-cafe-db
```

Cloudflare in ra một UUID. Copy UUID, dán vào **cả hai** mục `database_id` đang trỏ tới `moc-cafe-db` trong `wrangler.jsonc`. Lưu file.

> Không chạy migration remote khi chưa xác nhận tên database và account. Migration sẽ tạo/thay đổi bảng dữ liệu.

Áp dụng schema/menu mẫu lên D1 production:

```powershell
npm run db:migrate:remote
```

Khi hỏi xác nhận, đọc tên database, sau đó gõ `y` nếu đúng là `moc-cafe-db`. Sau khi xong, có thể kiểm tra migration:

```powershell
npx wrangler d1 migrations list moc-cafe-db --remote
```

Tất cả migration `0001` đến `0005` phải ở trạng thái đã áp dụng trước khi website được dùng. Không chạy lại migration bằng cách copy/paste SQL thủ công.

## 6. Tạo hoặc kiểm tra R2

Trước tiên trong Dashboard, chọn **R2 Object Storage** → **Enable R2** nếu chưa từng bật.

Kiểm tra bucket:

```powershell
npx wrangler r2 bucket list
```

Nếu thiếu, tạo hai bucket theo cấu hình hiện tại:

```powershell
npx wrangler r2 bucket create moc-cafe-product-images
npx wrangler r2 bucket create coffee-shop-images
```

`moc-cafe-product-images` là bucket thật sự được API upload ảnh dùng. Bucket `coffee-shop-images` chỉ cần vì vẫn còn binding `s` trong `wrangler.jsonc`; xem phần 4.

## 7. Tạo Vectorize cho chatbot RAG

Vectorize không được coi là local simulation mặc định; cần tạo index trên Cloudflare trước. Project hiện gọi embedding model `@cf/google/embeddinggemma-300m` và README/config yêu cầu vector 768 chiều, cosine distance.

Kiểm tra index hiện có:

```powershell
npx wrangler vectorize list
```

Nếu **chưa** có index `moc-cafe-menu`, tạo một lần:

```powershell
npx wrangler vectorize create moc-cafe-menu --dimensions=768 --metric=cosine
```

Không tạo lại index cùng tên khi nó đã tồn tại. Dimension và metric là cấu hình nền của index; nếu dùng model embedding khác trong tương lai, phải xác nhận dimension rồi tạo index mới hoặc migration dữ liệu phù hợp.

## 8. Cấu hình secret và biến môi trường

### 8.1. Bắt buộc: admin

Đặt mã quản trị cho trang `/admin.html` và endpoint seed chatbot:

```powershell
npx wrangler secret put ADMIN_TOKEN
```

Khi terminal hỏi giá trị, nhập một chuỗi dài, riêng tư. Ký tự không hiện lúc gõ là bình thường. Ghi mã này vào password manager; không thể đọc lại giá trị secret từ Cloudflare sau khi lưu.

### 8.2. Catalog stream (tùy hạ tầng học phần)

Code hiện gửi event page view/click/submit/change tới `CATALOG_STREAM_URL`. Nếu chưa có URL ingest, website vẫn tiếp tục xử lý request, nhưng Worker sẽ ghi lỗi gửi Catalog vào log. Nếu đã có URL, lưu nó thành secret:

```powershell
npx wrangler secret put CATALOG_STREAM_URL
```

### 8.3. Tùy chọn: GHN, VNPay, ngân hàng

Chỉ cấu hình khi đã có thông tin thật/sandbox hợp lệ:

```powershell
npx wrangler secret put GHN_TOKEN
npx wrangler secret put GHN_SHOP_ID
npx wrangler secret put VNPAY_TMN_CODE
npx wrangler secret put VNPAY_HASH_SECRET
```

Biến GHN người gửi và biến bank được mô tả trong `README.md`. `BANK_NAME`, `BANK_BIN`, `BANK_ACCOUNT_NUMBER`, `BANK_ACCOUNT_HOLDER` sẽ được trả về trình duyệt qua `/api/config`; chỉ đặt tài khoản nhận tiền công khai của quán, không đặt secret tại đây.

## 9. Kiểm tra trước khi đưa lên Internet

Chạy ba lệnh sau theo đúng thứ tự:

```powershell
npm run typecheck
npm test
npx wrangler deploy --dry-run
```

- Nếu typecheck/test lỗi: dừng lại, sửa lỗi trước.
- `--dry-run` chỉ build/kiểm tra, không xuất bản Worker.
- Nếu báo `R2 bucket not found`, quay lại phần 6.
- Nếu báo `D1 binding ... database ... not found`, kiểm tra UUID ở phần 5.
- Nếu báo `Vectorize ... not found`, tạo index ở phần 7.

## 10. Deploy Worker

Khi ba bước kiểm tra hoàn tất:

```powershell
npm run deploy
```

Chỉ coi deploy thành công khi terminal hiện URL Worker và dòng upload/publish thành công, không có dòng `X [ERROR]`. Copy URL đó, ví dụ:

```text
https://moc-cafe-ordering.<tai-khoan>.workers.dev
```

## 11. Seed dữ liệu Vectorize cho chatbot

Deploy xong chưa có nghĩa FAQ đã ở Vectorize. Đăng nhập admin token ở bước 8 rồi gọi endpoint seed **một lần**.

Trong PowerShell, thay hai placeholder nhưng không commit lệnh có token vào file:

```powershell
$workerUrl = "https://moc-cafe-ordering.<tai-khoan>.workers.dev"
$headers = @{ Authorization = "Bearer <ADMIN_TOKEN>" }
Invoke-RestMethod -Method Post -Uri "$workerUrl/api/chat/seed" -Headers $headers
```

Kết quả đúng có dạng:

```text
seeded
------
<một số nguyên dương>
```

Nếu nhận `401`, token sai hoặc chưa đặt `ADMIN_TOKEN`. Nếu nhận `503`, kiểm tra binding AI, index Vectorize và quyền Workers AI của account. Endpoint seed đưa FAQ cùng các chunk menu vào index; request chat hiện chỉ lấy các match có `metadata.source = "faq"`, còn menu/giá được đọc mới từ D1 ở mỗi lần chat.

## 12. Kiểm tra hoạt động sau deploy

### 12.1. Health check

```powershell
Invoke-RestMethod "$workerUrl/api/health"
```

Phải nhận JSON có `status: ok`.

### 12.2. Test chatbot không cần giao diện

```powershell
$body = @{ message = "Quán có giao hàng không?"; history = @() } | ConvertTo-Json
Invoke-RestMethod -Method Post -Uri "$workerUrl/api/chat" -ContentType "application/json" -Body $body
```

Phải nhận trường `response`. Nếu nhận 503, không coi chatbot đã deploy thành công; xem bảng lỗi phần 14.

### 12.3. Test trên trình duyệt

1. Mở `$workerUrl`.
2. Kiểm tra menu hiện ra.
3. Thêm một món vào giỏ và mở checkout. Không dùng dữ liệu khách hàng thật khi đang test.
4. Nhấn **Chat với Mộc**, hỏi về giá hoặc giao hàng.
5. Mở `$workerUrl/admin.html`, nhập `ADMIN_TOKEN`, kiểm tra trang admin.
6. Nhấn `Ctrl + F5` nếu giao diện vẫn là bản cũ do cache trình duyệt.

## 13. Gắn domain riêng (không bắt buộc)

Sau khi `workers.dev` đã chạy ổn, vào Cloudflare Dashboard → **Workers & Pages** → `moc-cafe-ordering` → **Domains** → **Add Custom Domain**, nhập ví dụ `moccafe.vn` hoặc `datmon.moccafe.vn` rồi chọn Production.

Domain phải là zone đang được Cloudflare quản lý. Cloudflare tự tạo DNS record/certificate cho Custom Domain. Sau khi có domain, kiểm tra lại:

```text
https://<domain>/
https://<domain>/admin.html
https://<domain>/api/health
```

`www.domain` và `domain` là hai hostname khác nhau. Nếu dùng cả hai, cấu hình redirect một chiều để tránh hai URL cho cùng nội dung.

## 14. Bảng xử lý lỗi nhanh

| Thông báo/hiện tượng | Nguyên nhân thường gặp | Cách xử lý |
|---|---|---|
| `R2 bucket ... not found` | R2 chưa bật hoặc bucket thiếu | Bật R2, tạo bucket đúng tên config |
| `D1 binding DB ... not found` | `database_id` sai account/sai UUID | `wrangler d1 list`, copy lại UUID đúng |
| `Vectorize ... not found` | Chưa tạo `moc-cafe-menu` | Chạy lệnh phần 7 |
| `/api/chat` trả 503 | AI/index chưa sẵn sàng, model/binding sai, quota/account lỗi | Xem Worker Logs, kiểm tra `AI`, `MENU_VECTORIZE`, seed lại |
| `/api/chat/seed` trả 401 | Thiếu/sai `ADMIN_TOKEN` | Đặt lại secret rồi deploy/gọi lại |
| Chat không có FAQ phù hợp | Chưa seed sau deploy hoặc FAQ source cần cập nhật | Gọi `/api/chat/seed`; kiểm tra `src/data/menu.ts` |
| Trang cũ sau deploy | Cache trình duyệt | `Ctrl + F5`, ẩn danh, kiểm tra deployment list |
| Worker log báo Catalog stream | Thiếu/sai `CATALOG_STREAM_URL` | Đặt secret đúng hoặc xử lý tích hợp Catalog theo yêu cầu học phần |

Xem log trực tiếp trong Dashboard → Worker → **Logs**, hoặc dùng:

```powershell
npx wrangler tail
```

## 15. Khi cập nhật project sau này

| Bạn thay đổi gì? | Việc cần làm |
|---|---|
| HTML/CSS/JS hoặc TypeScript | `npm run typecheck`; `npm test`; `npm run deploy` |
| File migration SQL mới | Test local trước, `npm run db:migrate:remote`, sau đó deploy |
| FAQ/tri thức RAG | Deploy source thay đổi, rồi gọi `/api/chat/seed` |
| Giá/tên/menu trực tiếp trong D1 | Chat đọc menu mới ở lần hỏi sau; seed lại nếu muốn cập nhật chunk menu lưu trong index |
| Đổi model embedding | Không dùng index cũ nếu khác dimension; xác nhận dimension, tạo index mới, sửa config/code, seed lại |
| Đổi secret | `npx wrangler secret put <TEN_SECRET>`; kiểm tra endpoint liên quan |

## 16. Checklist trước khi công khai cho khách

- [ ] `npm run typecheck` và `npm test` thành công.
- [ ] D1 migration remote đã áp dụng.
- [ ] `PRODUCT_IMAGES`, `DB`, `AI`, `MENU_VECTORIZE` hoạt động.
- [ ] `ADMIN_TOKEN` đã đặt và được lưu an toàn.
- [ ] Chat seed thành công, `/api/chat` có trả lời.
- [ ] Test đặt món bằng dữ liệu thử, không gửi thông tin khách thật.
- [ ] Nếu bật VNPay/GHN: dùng đúng môi trường sandbox/production và test riêng.
- [ ] Nếu gắn domain: HTTPS, `/`, `/admin.html`, `/api/health` hoạt động.
- [ ] Không có secret trong Git, README, ảnh chụp hay JavaScript frontend.

## Nguồn kỹ thuật chính thức

- [Cloudflare Workers deployment](https://developers.cloudflare.com/workers/wrangler/commands/workers/)
- [Cloudflare D1](https://developers.cloudflare.com/d1/)
- [Cloudflare R2 binding](https://developers.cloudflare.com/workers/wrangler/configuration/)
- [Cloudflare Vectorize và Workers AI](https://developers.cloudflare.com/vectorize/get-started/embeddings/)
- [Cloudflare Custom Domains](https://developers.cloudflare.com/workers/configuration/routing/custom-domains/)
