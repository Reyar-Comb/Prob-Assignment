import matplotlib.pyplot as plt
import numpy as np

def draw(errors: list[float]) -> None:
    plt.figure(figsize=(10, 5))

    # 绘制直方图，使用 density=True 使其归一化
    n, bins, patches = plt.hist(errors, bins=100, edgecolor='black', alpha=0.7, density=True, label='Data')

    # 计算均值和标准差
    mean = np.mean(errors)
    std = np.std(errors)

    # 生成正态分布曲线
    x = np.linspace(min(errors), max(errors), 1000)
    normal_curve = (1 / (std * np.sqrt(2 * np.pi))) * np.exp(-0.5 * ((x - mean) / std) ** 2)
    
    # 绘制正态分布曲线
    plt.plot(x, normal_curve, 'r-', linewidth=2, label=f'Normal Fit\nμ={mean:.2f}, σ={std:.2f}')

    plt.xlabel('Timing Error (ms)')
    plt.ylabel('Probability Density')
    plt.title('Timing Errors Distribution')
    plt.grid(axis='y', alpha=0.75)
    plt.legend()

    plt.tight_layout()
    plt.show()




if __name__ == "__main__":
    name = input("Enter filename to read (fade.csv or fade_inkle.csv): ").strip()
    with open(name, "r") as f:
        lines = f.readlines()[1:]  # Skip header
        errors = [float(line.split(',')[0]) for line in lines]
    draw(errors)