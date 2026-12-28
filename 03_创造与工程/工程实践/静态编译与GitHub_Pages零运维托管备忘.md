---
title: "静态编译与 GitHub Pages 零运维托管实践备忘"
topic: "创造与工程"
type: reference
depth: L1
date: "2026-01-25"
tags: ["软件与架构"]
demo: true
---

# 静态编译与 GitHub Pages 零运维托管实践备忘

整理了 GitHub Actions `upload-pages-artifact` 与 `deploy-pages` 的最小权限配置清单，无需维护第三方服务器或证书续期，Push 即完成增量构建与全球 CDN 分发。
