# 📄 Báo cáo Kỹ thuật: Vấn đề "Nghiêng ảnh" (EXIF Orientation)

## 🧭 Tổng quan
Trong các hệ thống xử lý ảnh hiện đại (SaaS, ERP, OCR, AI pipeline), lỗi ảnh bị xoay sai chiều là bug phổ biến do EXIF Orientation.

---

## 1. 📌 Mô tả vấn đề
- Camera không xoay pixel, chỉ lưu metadata EXIF
- Pixel thực tế có thể bị nghiêng

### Hiện tượng
- Mobile / Browser: đúng chiều
- Canvas / Backend: sai chiều

---

## 2. 🔬 Reproduce

### HTML

- https://jsfiddle.net/ubs05vzq/2/

<img src="image.jpg" />

### CSS disable EXIF
img { image-orientation: none; }

### Canvas
ctx.drawImage(img, 0, 0);

---

## 3. ☁️ Cloud Storage Issue
- Upload trực tiếp (Presigned URL)
- Ảnh lưu bị nghiêng
- OCR / AI sai
- Tốn storage

---

## 4. 🛠️ Solutions

### Backend (Recommended)
```ts
import sharp from 'sharp';

await sharp(fileBuffer)
  .rotate()
  .toFormat('webp')
  .toBuffer();
```

### Client
```js
import imageCompression from 'browser-image-compression';
await imageCompression(file, { exifOrientation: true });
```

### CDN
https://cdn.example.com/image.jpg?auto=rotate

---

## 5. 🏗️ Architecture
Client → Upload → Storage → Backend Process → CDN

---

## 6. 🔥 Golden Rule
Luôn normalize Orientation = 1 trước khi lưu

---

## 7. ✅ Checklist
- rotate()
- compress
- resize
- strip EXIF
- test iPhone

---

## 8. 🎯 Conclusion
- EXIF là metadata
- Pixel mới là sự thật
- Luôn normalize ngay từ đầu pipeline
