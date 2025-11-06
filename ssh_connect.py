# ssh_connect.py
import paramiko

# 创建 SSH 客户端
client = paramiko.SSHClient()

# 自动添加主机密钥（生产环境中应更安全地处理）
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())

try:
    # 连接到一个假设的服务器（你需要替换成真实信息）
    print("正在连接到服务器...")
    client.connect('htttps://github.com', username='NightFree2', password='Night348159@')
    
    # 执行一个简单的命令
    stdin, stdout, stderr = client.exec_command('ls -l')
    
    # 打印命令输出
    print("服务器文件列表：")
    print(stdout.read().decode())
    
    print("连接成功！")

except Exception as e:
    print(f"连接失败: {e}")

finally:
    # 关闭连接
    client.close()