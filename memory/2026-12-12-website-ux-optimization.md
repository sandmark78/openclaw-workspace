# 网站体验优化方案 - 2026-12-12

## 核心问题
之前的优化只是统一了结构（导航/Footer/CSS），但没有真正从**阅读体验**出发。

## 用户场景分析

### 手机阅读（70%流量）
- **痛点**：字体太小、触摸目标太近、水平滚动、加载慢
- **需求**：大字体、大按钮、单列布局、快速加载
- **关键指标**：触摸目标≥44px、字体≥16px、无水平滚动

### 电脑阅读（30%流量）
- **痛点**：信息密度低、留白过多、导航不便
- **需求**：双列卡片、侧边栏、快速跳转
- **关键指标**：信息密度、导航效率、视觉层次

### 深度阅读场景
- **痛点**：长文章眼睛疲劳、找不到重点、无法快速定位
- **需求**：舒适行高、段落间距、目录导航、高亮标注
- **关键指标**：行高1.8-2.0、段间距、最大宽度65字符

---

## 优化方案

### 1. 移动端体验（P0）

#### 1.1 触摸优化
```css
/* 所有可点击元素最小 44px */
button, a, .filter-tag, .card-title a {
  min-height: 44px;
  min-width: 44px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
}

/* 触摸反馈 */
.filter-tag:active, .article-card:active {
  transform: scale(0.98);
  transition: transform 0.1s;
}
```

#### 1.2 字体优化
```css
/* 移动端字体不小于 16px */
@media (max-width: 600px) {
  body { font-size: 16px; }
  .card-title { font-size: 1.1rem; }
  .card-excerpt { font-size: 0.95rem; }
  .card-meta { font-size: 0.85rem; }
}
```

#### 1.3 布局优化
```css
/* 移动端单列，卡片全宽 */
@media (max-width: 600px) {
  .article-grid { grid-template-columns: 1fr; gap: 12px; }
  .article-card { padding: 16px; }
  .container { padding: 0 16px; } /* 减少边距，增加内容宽度 */
}
```

### 2. 阅读舒适度（P0）

#### 2.1 行高与段间距
```css
/* 正文行高 1.8，段间距 1.5em */
.article-content {
  line-height: 1.8;
  letter-spacing: 0.02em;
}
.article-content p {
  margin-bottom: 1.5em;
}

/* 最大宽度 65 字符（中文约 32 字符） */
.article-content {
  max-width: 65ch;
  margin: 0 auto;
}
```

#### 2.2 视觉层次
```css
/* 标题层次清晰 */
h1 { font-size: 2rem; margin: 2em 0 1em; }
h2 { font-size: 1.5rem; margin: 1.8em 0 0.8em; }
h3 { font-size: 1.2rem; margin: 1.5em 0 0.6em; }

/* 引用块突出 */
blockquote {
  border-left: 4px solid var(--accent);
  padding-left: 1.5em;
  margin: 1.5em 0;
  color: var(--text-body);
  font-style: italic;
}
```

### 3. 导航便利（P1）

#### 3.1 固定顶部导航（移动端）
```css
@media (max-width: 600px) {
  .site-header {
    position: sticky;
    top: 0;
    background: var(--bg);
    z-index: 100;
    padding: 12px 0;
    border-bottom: 1px solid var(--border);
  }
  .site-header h1 { font-size: 1.3rem; }
  .site-header .subtitle { display: none; } /* 移动端隐藏副标题 */
}
```

#### 3.2 返回顶部按钮
```html
<button class="back-to-top" onclick="window.scrollTo({top:0,behavior:'smooth'})">
  ↑ 返回顶部
</button>
```

```css
.back-to-top {
  position: fixed;
  bottom: 24px;
  right: 24px;
  width: 48px;
  height: 48px;
  border-radius: 50%;
  background: var(--accent);
  color: white;
  border: none;
  cursor: pointer;
  opacity: 0;
  transition: opacity 0.3s;
  z-index: 99;
}
.back-to-top.visible { opacity: 1; }
```

```javascript
// 滚动 300px 后显示
window.addEventListener('scroll', () => {
  const btn = document.querySelector('.back-to-top');
  if (btn) btn.classList.toggle('visible', window.scrollY > 300);
});
```

### 4. 内容发现（P1）

#### 4.1 相关文章推荐
在文章底部添加"相关阅读"：
```html
<div class="related-articles">
  <h3>📖 相关阅读</h3>
  <div class="related-grid">
    <a href="..." class="related-card">...</a>
    <a href="..." class="related-card">...</a>
  </div>
</div>
```

#### 4.2 标签云（首页侧边栏或顶部）
```html
<div class="tag-cloud">
  <a href="?tag=AI" class="tag">AI <span class="count">128</span></a>
  <a href="?tag=安全" class="tag">安全 <span class="count">86</span></a>
  ...
</div>
```

### 5. 视觉优化（P2）

#### 5.1 夜间模式
```css
@media (prefers-color-scheme: dark) {
  :root {
    --bg: #1a1a1a;
    --bg-warm: #242424;
    --bg-card: #2a2a2a;
    --text: #e0e0e0;
    --text-body: #b0b0b0;
    --text-muted: #808080;
    --border: #3a3a3a;
    --accent: #8ab88e;
  }
}
```

#### 5.2 图片懒加载
```html
<img src="placeholder.jpg" data-src="real.jpg" loading="lazy" alt="...">
```

### 6. 性能优化（P2）

#### 6.1 关键 CSS 内联
将首屏关键 CSS 内联到 `<head>`，其余异步加载：
```html
<style>/* 关键 CSS */</style>
<link rel="preload" href="/styles/main.css" as="style" onload="this.onload=null;this.rel='stylesheet'">
<noscript><link rel="stylesheet" href="/styles/main.css"></noscript>
```

#### 6.2 字体预加载
```html
<link rel="preload" href="https://fonts.googleapis.com/css2?family=Noto+Serif+SC:wght@400;600;700&family=Noto+Sans+SC:wght@400;500;600&display=swap" as="style" onload="this.onload=null;this.rel='stylesheet'">
```

---

## 优先级排序

### P0（立即执行）
1. ✅ 移动端触摸优化（44px 最小目标）
2. ✅ 移动端字体优化（≥16px）
3. ✅ 阅读舒适度（行高 1.8、段间距 1.5em）
4. ✅ 固定顶部导航（移动端）

### P1（本周完成）
5. 返回顶部按钮
6. 相关文章推荐
7. 标签云

### P2（下周完成）
8. 夜间模式
9. 图片懒加载
10. 关键 CSS 内联

---

## 验收标准

### 移动端（iPhone 12 / 375px）
- [ ] 所有按钮可轻松点击（≥44px）
- [ ] 字体清晰可读（≥16px）
- [ ] 无水平滚动
- [ ] 首屏加载 < 2s

### 电脑端（1920px）
- [ ] 双列卡片布局
- [ ] 信息密度合理
- [ ] 导航快速可达

### 阅读体验
- [ ] 行高舒适（1.8）
- [ ] 段间距清晰（1.5em）
- [ ] 最大宽度 65 字符
- [ ] 视觉层次分明

---

**下一步**：立即执行 P0 优化，然后测试验收。
