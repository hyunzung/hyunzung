# 구구단 프로그램
print("=" * 50)
print("구 구 단".center(50))
print("=" * 50)

for i in range(2, 10):
    print(f"\n[{i}단]")
    for j in range(1, 10):
        result = i * j
        print(f"{i} × {j} = {result}")

print("\n" + "=" * 50)
