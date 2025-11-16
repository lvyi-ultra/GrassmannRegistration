import numpy as np
from scipy.spatial.transform import Rotation as R

# 定义真实的旋转和平移
gt_rotation_deg = [30, 45, 60]  # 欧拉角（度）
gt_translation = np.array([2.0, 1.5, -1.0])

# 转换为旋转矩阵
gt_rot = R.from_euler('xyz', gt_rotation_deg, degrees=True).as_matrix()

print("Ground Truth Transformation:")
print("Rotation Matrix:")
print(gt_rot)
print("\nTranslation Vector:")
print(gt_translation)

# 定义模型平面（3个平面，每个由3个点定义）
model_planes = [
    [[0.0, 0.0, 0.0], [1.0, 0.0, 0.0], [0.0, 1.0, 0.0]],  # XY平面
    [[0.5, 0.5, 0.0], [1.5, 0.5, 0.0], [0.5, 1.5, 0.0]],  # 平移的XY平面
    [[0.0, 0.0, 0.5], [1.0, 0.0, 0.5], [0.0, 1.0, 0.5]],  # Z=0.5的平面
]

# 生成数据平面（应用旋转和平移变换）
data_planes = []
for plane in model_planes:
    transformed_plane = []
    for point in plane:
        point = np.array(point)
        # 应用变换: p_data = R * (p_model - t)
        transformed_point = gt_rot @ (point - gt_translation)
        transformed_plane.append(transformed_point)
    data_planes.append(transformed_plane)

# 保存模型平面
with open('/home/user/GrassmannRegistration/model_planes.txt', 'w') as f:
    f.write(f"{len(model_planes)}\n")
    for i, plane in enumerate(model_planes):
        p1, p2, p3 = plane
        f.write(f"{p1[0]} {p1[1]} {p1[2]} {p2[0]} {p2[1]} {p2[2]} {p3[0]} {p3[1]} {p3[2]} {i}\n")

# 保存数据平面
with open('/home/user/GrassmannRegistration/data_planes.txt', 'w') as f:
    f.write(f"{len(data_planes)}\n")
    for i, plane in enumerate(data_planes):
        p1, p2, p3 = plane
        f.write(f"{p1[0]} {p1[1]} {p1[2]} {p2[0]} {p2[1]} {p2[2]} {p3[0]} {p3[1]} {p3[2]} {i}\n")

print("\n示例数据文件已生成:")
print("- model_planes.txt (模型平面)")
print("- data_planes.txt (经过旋转和平移变换的数据平面)")
