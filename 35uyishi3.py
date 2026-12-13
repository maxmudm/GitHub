def rearrange_by_frequency(nums):
    
    chastota = {}
    for son in nums:
        if son in chastota:
            chastota[son] = chastota[son] + 1
        else:
            chastota[son] = 1

    natija = sorted(nums, key=lambda son: (-chastota[son], son))
    return natija

nums = [4, 5, 6, 5, 4, 3, 4]
print(rearrange_by_frequency(nums))