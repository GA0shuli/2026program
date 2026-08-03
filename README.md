# 🏐 小排圈 - 排球爱好者综合社交平台

一个集**社区、商城、约球、赛事、AI分析**于一体的排球爱好者移动端应用。

---

## 🚀 快速开始（本地运行）

### 环境要求
- Python 3.10+
- Node.js 18+
- Git

### 1. 启动后端
```bash
cd volleyball_circle

# 创建虚拟环境（首次）
uv venv
uv pip install -r requirements.txt

# 数据库迁移
.venv\Scripts\python.exe manage.py migrate

# 创建种子数据
.venv\Scripts\python.exe seed_data.py

# 启动服务
.venv\Scripts\python.exe manage.py runserver 0.0.0.0:8000
```

### 2. 启动前端（开发模式，前后端分离）
```bash
cd frontend
npm install
npm run dev
```
前端运行在 `http://localhost:3000`，API 自动代理到后端 `8000` 端口。

### 3. 一体化运行（生产模式，单端口）
```bash
cd frontend && npm run build    # 构建前端
cd ../volleyball_circle
.venv\Scripts\python.exe manage.py collectstatic --noinput
.venv\Scripts\python.exe manage.py runserver 0.0.0.0:8000
```
打开 `http://localhost:8000` 即为完整网站。

---

## 🔑 测试账号

| 角色 | 用户名 | 密码 | 入口 |
|------|--------|------|------|
| **管理员** | `gao` | `070208` | `localhost:8000/admin/` |
| **商家** | `gao` | `070208` | `localhost:8000/merchant-login` |
| **普通用户** | `排球少年` | `pass123` | `localhost:8000/login` |
| | `扣球王者` | `pass123` | |
| | `自由人大神` | `pass123` | |
| | `排球小萌新` | `pass123` | |
| | `二传手` | `pass123` | |

> 新用户在注册页直接注册即可。商家需在商家登录页点"注册入驻"。

---

## 📱 功能模块

### 用户端
| 模块 | 功能 |
|------|------|
| 🔐 **认证** | 注册/登录（手机号必填）、JWT 鉴权 |
| 🏠 **首页** | 帖子流、点赞、收藏、评论、发布帖子、删除自己的帖子 |
| 🔍 **发现** | 帖子搜索 |
| 🛍️ **商城** | 商品浏览（得物风格）、分类筛选、排序、购物车、下单支付 |
| 🏐 **约球** | 活动列表、报名/取消、发起约球 |
| 🏆 **赛事** | 17个赛事、关注、赛事社区讨论 |
| 👤 **我的** | 个人信息编辑、头像上传、我的帖子/点赞/收藏/评论、订单管理、资料编辑（排球水平/类型/位置/球龄） |

### 商家端
| 功能 | 说明 |
|------|------|
| 🏪 **商家入驻** | 独立注册/登录 |
| 📦 **商品管理** | 添加/编辑/删除/上下架 |
| 📸 **图片上传** | 为商品上传真实图片 |

### 管理后台
- Django Admin: `localhost:8000/admin/`
- 管理用户、帖子、商品、订单、活动、赛事等全部数据

---

## 🛠 技术栈

| 层级 | 技术 |
|------|------|
| 前端 | Vue 3 + Vite + Pinia + Vue Router + Element Plus + Axios |
| 后端 | Django 6 + Django REST Framework + SimpleJWT |
| 数据库 | SQLite（开发）/ PostgreSQL（生产） |
| 部署 | Railway / Docker + Nginx |

---

## 📂 项目结构

```
my-project/
├── frontend/                  # Vue3 前端
│   ├── src/
│   │   ├── views/             # 页面组件（Home, Shop, Events, Profile...）
│   │   ├── stores/            # Pinia 状态管理（auth, cart）
│   │   ├── router/            # Vue Router 路由
│   │   ├── utils/             # API 封装
│   │   └── style.css          # 全局样式
│   └── vite.config.js
├── volleyball_circle/         # Django 后端
│   ├── volleyball_circle/     # 项目配置（settings, urls）
│   ├── users/                 # 用户模块
│   ├── posts/                 # 帖子/评论/点赞/收藏
│   ├── products/              # 商品/购物车/订单
│   ├── activities/            # 约球活动
│   ├── events/                # 赛事
│   ├── analysis/              # AI 分析
│   └── seed_data.py           # 测试数据脚本
├── docs/                      # 需求文档
└── railway.json               # Railway 部署配置
```

---

## 🌐 部署到 Railway（免费）

1. 将项目上传到 GitHub
2. 访问 [Railway.app](https://railway.app) 用 GitHub 登录
3. 点 **New Project** → **Deploy from GitHub repo** → 选择仓库
4. Railway 自动读取 `railway.json`，等待 3-5 分钟
5. 获得公网地址 `https://xxx.railway.app` → 朋友在世界任何地方都能打开

> 首次部署后 Railway 会自动执行：安装依赖 → 数据库迁移 → 收集静态文件 → 启动服务

---

## 🎨 设计风格

- 主色调：暖橙 `#FF6B35`
- 移动端优先（max-width: 480px）
- 毛玻璃导航栏
- 得物风格商品卡片
- 圆角 + 柔和阴影

---

**小排圈** - 让每个排球爱好者找到归属 🏐
