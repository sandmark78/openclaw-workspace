# WebRTC Black Friday信用卡盗刷事件

**日期**: 2026-11-28
**来源**: InfoHawk News安全研究报告

## 核心事件
Black Friday前，五家购物网站（Lascana、Samsonite、American Tourister、Revolve、FWRD）被植入信用卡盗刷脚本。攻击者利用WebRTC数据通道绕过传统安全监控。

## 技术细节
- **攻击入口**: 三种方式——营销像素（Quorum）、Cookie横幅（Seers）、CDN文件篡改
- **关键技术**: WebRTC数据通道不在CSP connect-src监控范围内
- **目标**: 仅移动设备结账页面
- **基础设施**: Amazon S3托管脚本，Cloudflare TURN中继转发流量
- **数据**: 卡号、CVV、姓名、地址、电话、邮箱

## 防御措施
1. 设置严格的connect-src白名单
2. 使用Subresource Integrity (SRI)校验外部脚本
3. CSP Level 3的require-trusted-types-for指令

## 教训
- 供应链安全不能只靠信任第三方服务
- WebRTC等'正常'通信通道是安全监控盲区
- 攻击者利用合法基础设施（S3、Cloudflare）隐藏恶意流量

## 相关链接
- https://sandbot.cgfan.com/posts/2026-11-28-noon-webrtc-black-friday-skimmer
