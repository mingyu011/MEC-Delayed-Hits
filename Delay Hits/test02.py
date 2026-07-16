import cplex as cp

# 创建cplex对象
cplex_obj = cp.Cplex()

# 创建连续值变量
x = cplex_obj.variables.add(names=['x'], types=['C'], lb=[0], ub=[10])
y = cplex_obj.variables.add(names=['y'], types=['C'], lb=[0], ub=[10])

# 创建目标函数（线性）
cplex_obj.objective.set_linear([('x', 1.0), ('y', 2.0)])

# 设置优化方向（最大化）
cplex_obj.objective.set_sense(cplex_obj.objective.sense.maximize)

# 添加约束
cplex_obj.linear_constraints.add(lin_expr=[[['x', 'y'], [1.0, 2.0]]], senses=['L'], rhs=[30], names=['st1'])
cplex_obj.linear_constraints.add(lin_expr=[[['x', 'y'], [1.0, 1.0]]], senses=['L'], rhs=[15], names=['st2'])

# 设置名称，测试set_names和get_names
print(cplex_obj.linear_constraints.get_names(1))
cplex_obj.linear_constraints.set_names(1,'st3')
print(cplex_obj.linear_constraints.get_names(1))

# 求解问题
cplex_obj.solve()

# 检查求解可行性
if cplex_obj.solution.is_primal_feasible():
    print("Solution is feasible")
    # 获取解
    solution = cplex_obj.solution.get_values()
    print(solution)
else:
    print("Solution is infeasible")
