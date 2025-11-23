@echo off
echo ========================================
echo 萌宝播客自动化系统 - 安装脚本
echo ========================================
echo.

echo [1/5] 检查 Node.js...
node --version >nul 2>&1
if errorlevel 1 (
    echo ✗ 未安装 Node.js，请先安装：https://nodejs.org/
    pause
    exit /b 1
)
echo ✓ Node.js 已安装

echo.
echo [2/5] 检查 Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo ✗ 未安装 Python，请先安装：https://www.python.org/
    pause
    exit /b 1
)
echo ✓ Python 已安装

echo.
echo [3/5] 安装 n8n...
call npm install -g n8n
if errorlevel 1 (
    echo ✗ n8n 安装失败
    pause
    exit /b 1
)
echo ✓ n8n 安装成功

echo.
echo [4/5] 安装 Python 依赖...
pip install -r requirements.txt
if errorlevel 1 (
    echo ✗ Python 依赖安装失败
    pause
    exit /b 1
)
echo ✓ Python 依赖安装成功

echo.
echo [5/5] 创建必要目录...
if not exist "output" mkdir output
if not exist "temp" mkdir temp
if not exist "logs" mkdir logs
echo ✓ 目录创建完成

echo.
echo ========================================
echo 安装完成！
echo ========================================
echo.
echo 下一步：
echo 1. 复制 .env.example 为 .env
echo 2. 填写 API 密钥
echo 3. 运行 start.bat 启动服务
echo.
pause
