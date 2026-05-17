import torch
import torch.nn as nn
import numpy as np

# 1. 自动选择GPU/CPU
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(f"当前使用设备: {device}")

# 2. 构造数据 y = 2x + 1
x_values = [i for i in range(11)]
x_train = np.array(x_values, dtype=np.float32).reshape(-1, 1)
y_values = [2 * i + 1 for i in x_values]
y_train = np.array(y_values, dtype=np.float32).reshape(-1, 1)

# 3. 定义模型
class LinearRegressionModule(nn.Module):
    def __init__(self, input_dim, output_dim):
        super().__init__()
        self.linear = nn.Linear(input_dim, output_dim)

    def forward(self, x):
        return self.linear(x)

# 4. 模型移到GPU
model = LinearRegressionModule(1, 1).to(device)

# 超参数
epochs = 10000
learning_rate = 0.01

# 优化器、损失函数
optimizer = torch.optim.SGD(model.parameters(), lr=learning_rate)
criterion = nn.MSELoss()

# 训练
for epoch in range(1, epochs + 1):
    # 转张量并送入GPU
    inputs = torch.from_numpy(x_train).to(device)
    labels = torch.from_numpy(y_train).to(device)

    # 前向传播
    optimizer.zero_grad()
    outputs = model(inputs)
    loss = criterion(outputs, labels)

    # 反向传播 + 参数更新
    loss.backward()
    optimizer.step()

    # 打印日志
    if epoch % 50 == 0:
        print(f'epoch {epoch:4d}, loss = {loss.item():.8f}')

# 输出拟合参数
print("\n==== 训练完成 拟合参数 ====")
w = model.linear.weight.item()
b = model.linear.bias.item()
print(f"权重 w = {w:.4f} （理想值 2.0）")
print(f"偏置 b = {b:.4f} （理想值 1.0）")

# 加一行测试预测
print("\n==== 测试预测 ====")
test_x = torch.tensor([[5.0]], dtype=torch.float32).to(device)
pred_y = model(test_x)
print(f"x=5 时，预测y={pred_y.item():.2f}，真实y={2*5+1}")