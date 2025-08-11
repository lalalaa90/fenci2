# 🚀 部署指南

## 当前状态

您的项目已经成功部署到Vercel：
- **主域名**: https://fenci1.vercel.app
- **备用域名**: https://fenci1-lalalaa90s-projects.vercel.app

## 📋 项目文件清单

确保以下文件都已正确配置：

### 核心文件
- ✅ `api/index.py` - 主要API函数
- ✅ `index.html` - 前端界面
- ✅ `vercel.json` - Vercel配置
- ✅ `requirements.txt` - Python依赖
- ✅ `dictionaries/` - 词典文件

### 配置文件
- ✅ `README.md` - 项目说明
- ✅ `runtime.txt` - Python运行时版本

## 🔄 重新部署步骤

如果您需要重新部署（比如修改了代码），请按以下步骤操作：

### 1. 提交代码到GitHub
```bash
git add .
git commit -m "更新API响应格式和前端界面"
git push origin main
```

### 2. Vercel自动部署
- Vercel会自动检测到代码变更
- 自动触发新的部署
- 部署完成后，新版本会自动生效

### 3. 验证部署
访问 https://fenci1.vercel.app 验证功能是否正常

## 🧪 功能测试

### API测试
```bash
# 测试服务状态
curl https://fenci1.vercel.app/

# 测试分词功能
curl -X POST https://fenci1.vercel.app/api/segment \
  -H "Content-Type: application/json" \
  -d '{"text": "人工智能和机器学习技术正在快速发展", "algorithm": "advanced"}'
```

### 网页测试
1. 访问 https://fenci1.vercel.app
2. 输入测试文本
3. 选择分词算法
4. 点击"开始分词"
5. 查看结果

## 🔧 故障排除

### 如果部署失败
1. 检查 `vercel.json` 配置是否正确
2. 确认所有依赖都在 `requirements.txt` 中
3. 查看Vercel部署日志

### 如果API不工作
1. 检查 `api/index.py` 文件是否正确
2. 确认路由配置是否正确
3. 测试本地运行是否正常

### 如果前端不显示
1. 检查 `index.html` 文件是否存在
2. 确认 `vercel.json` 中的静态文件配置
3. 检查浏览器控制台是否有错误

## 📞 支持

如果遇到问题，请：
1. 检查Vercel部署日志
2. 查看GitHub Issues
3. 联系技术支持

## 🎉 部署成功标志

当您看到以下内容时，说明部署成功：
- 网站可以正常访问
- API接口返回正确的JSON格式
- 分词功能正常工作
- 前端界面美观且功能完整
