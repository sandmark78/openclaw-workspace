# OpenSSH 默认密钥切换 P-384 + NSA 警告 ECC P-256 已被破解

**日期**: 2026-12-06
**来源**: HN (567分) + Anthropic/OpenAI 联合声明
**文章**: 2026-12-06-early-openssh-ecdsa-p384-switch.html

## 核心事件

1. **OpenSSH 切换默认密钥**: 从 Ed25519 切换到 ECDSA NIST P-384
2. **NSA 同日警告**: ECC P-256 曲线已被破解（AI 可能重新发现 NSA 自 2015 年已知的攻击）
3. **矛盾**: OpenSSH 选 P-384 作为新默认，但 NSA 说 ECC 256 位已不安全

## 关键数据

- P-384: 384 位椭圆曲线，目前仍安全
- P-256: 256 位，已被 AI 攻击破解
- NSA 声称 2015 年就知道攻击方法（未公开）

## 教训

1. **密码学迁移要快**: PQC（后量子密码）不是未来，是现在
2. **默认配置很重要**: OpenSSH 默认密钥影响全球数亿服务器
3. **AI 加速密码分析**: 传统"256位安全"假设正在崩塌

## 行动项

- [ ] 检查自己服务器的 SSH 密钥类型: `ssh-keygen -l -f /etc/ssh/ssh_host_ecdsa_key`
- [ ] 考虑迁移到 PQC 算法（CRYSTALS-Kyber/Dilithium）
- [ ] 关注 NIST PQC 标准化进展

## 关联

- 2026-12-03 NSA 呼吁"立即过渡到后量子密码"
- Anthropic/OpenAI 密码学联合声明
