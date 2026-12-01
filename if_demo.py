age = 20
vip = True
if age >= 18:
    if vip:
        print("欢迎 VIP 用户")
    else:
        print("欢迎普通用户")
else:
    print("未成年禁止访问")

# 第二任意模式
age = int(input("请输入年龄:"))  # int 整数
vip = True
if age >= 18:
    if vip:
        print("欢迎 VIP 用户")
    else:
        print("欢迎普通用户")
else:
    print("未成年禁止访问")

age = float(input("请输入年龄:"))  # float 浮点数
vip = False
if age >= 18:
    if vip:
        print("欢迎 VIP 用户")
    else:
        print("欢迎普通用户")
else:
    print("未成年禁止访问")
